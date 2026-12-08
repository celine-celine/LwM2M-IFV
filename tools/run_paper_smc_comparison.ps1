param(
    [string]$Verifyta = $env:UPPAAL_VERIFYTA,
    [int]$Seed = 20260724,
    [int]$Runs = 200,
    [string]$OutDir
)

$ErrorActionPreference = "Stop"
$repoRoot = Split-Path -Parent $PSScriptRoot

if (-not $Verifyta) {
    $Verifyta = "C:\Program Files\UPPAAL-5.0.0\app\bin\verifyta.exe"
}
if (-not (Test-Path -LiteralPath $Verifyta)) {
    throw "verifyta.exe was not found: $Verifyta"
}
if (-not $OutDir) {
    $OutDir = Join-Path $repoRoot "results\paper-smc-moderate-20260724"
}

$modelDir = Join-Path $OutDir "models"
$queryDir = Join-Path $OutDir "queries"
$rawDir = Join-Path $OutDir "raw"
New-Item -ItemType Directory -Force -Path $modelDir, $queryDir, $rawDir | Out-Null
Remove-Item -LiteralPath (Join-Path $queryDir "observation-c.q") -Force -ErrorAction SilentlyContinue

function Set-SinglePattern {
    param(
        [Parameter(Mandatory = $true)][string]$Text,
        [Parameter(Mandatory = $true)][string]$Pattern,
        [Parameter(Mandatory = $true)][string]$Replacement,
        [Parameter(Mandatory = $true)][string]$Source
    )

    $count = ([regex]::Matches($Text, $Pattern)).Count
    if ($count -ne 1) {
        throw "Expected one match for '$Pattern' in '$Source'; found $count."
    }
    return [regex]::Replace($Text, $Pattern, $Replacement)
}

function Write-Utf8NoBom {
    param(
        [Parameter(Mandatory = $true)][string]$Path,
        [Parameter(Mandatory = $true)][string]$Text
    )

    [IO.File]::WriteAllText($Path, $Text, [Text.UTF8Encoding]::new($false))
}

function New-OnboardingVariant {
    param(
        [Parameter(Mandatory = $true)][string]$Source,
        [Parameter(Mandatory = $true)][string]$Target,
        [Parameter(Mandatory = $true)][bool]$DtlsEnabled,
        [Parameter(Mandatory = $true)][int]$MaxRetransmit,
        [Parameter(Mandatory = $true)][ValidateSet("bootstrap", "registration")][string]$Phase
    )

    $text = [IO.File]::ReadAllText($Source)
    $dtls = $DtlsEnabled.ToString().ToLowerInvariant()
    $text = Set-SinglePattern $text 'const bool DTLS_ENABLED = (?:true|false);' "const bool DTLS_ENABLED = $dtls;" $Source
    $text = Set-SinglePattern $text 'const int MAX_RETRANSMIT = \d+;' "const int MAX_RETRANSMIT = $MaxRetransmit;" $Source

    if ($Phase -eq "bootstrap") {
        $text = Set-SinglePattern $text 'const int WEIGHT_CONFIG_SUCCESS = \d+;' 'const int WEIGHT_CONFIG_SUCCESS = 970;' $Source
        $text = Set-SinglePattern $text 'const int WEIGHT_CONFIG_LOSS = \d+;' 'const int WEIGHT_CONFIG_LOSS = 30;' $Source
    } else {
        foreach ($name in "WEIGHT_REGISTER_SUCCESS", "WEIGHT_OBJECT_SUCCESS") {
            $text = Set-SinglePattern $text "const int $name = \d+;" "const int $name = 970;" $Source
        }
        foreach ($name in "WEIGHT_REGISTER_LOSS", "WEIGHT_OBJECT_LOSS") {
            $text = Set-SinglePattern $text "const int $name = \d+;" "const int $name = 30;" $Source
        }
    }

    Write-Utf8NoBom $Target $text
}

function New-ObservationVariant {
    param(
        [Parameter(Mandatory = $true)][string]$Source,
        [Parameter(Mandatory = $true)][string]$Target
    )

    $text = [IO.File]::ReadAllText($Source)
    $text = Set-SinglePattern $text 'const int WEIGHT_SUCCESS = \d+;' 'const int WEIGHT_SUCCESS = 970;' $Source
    $text = Set-SinglePattern $text 'const int WEIGHT_LOSS = \d+;' 'const int WEIGHT_LOSS = 30;' $Source
    Write-Utf8NoBom $Target $text
}

function Invoke-SmcRun {
    param(
        [Parameter(Mandatory = $true)][string]$Name,
        [Parameter(Mandatory = $true)][string]$Model,
        [Parameter(Mandatory = $true)][string]$Query
    )

    $output = (& $Verifyta -r $Seed $Model $Query 2>&1 | Out-String)
    if ($LASTEXITCODE -ne 0 -or $output -match 'Aborted|Time-lock error|\[error\]') {
        throw "verifyta failed for '$Name'.`n$output"
    }
    Write-Utf8NoBom (Join-Path $rawDir "$Name.txt") $output
    return $output
}

function Get-Probability {
    param([Parameter(Mandatory = $true)][string]$Output)

    $match = [regex]::Match(
        $Output,
        '\((\d+)/(\d+) runs\) Pr\([^\r\n]*\) in \[([0-9.]+),([0-9.]+)\]'
    )
    if (-not $match.Success) {
        throw "Probability result was not found in verifyta output."
    }
    return [pscustomobject]@{
        success = [int]$match.Groups[1].Value
        total = [int]$match.Groups[2].Value
        lower = [double]$match.Groups[3].Value
        upper = [double]$match.Groups[4].Value
    }
}

function Get-Expectations {
    param([Parameter(Mandatory = $true)][string]$Output)

    $results = @()
    $lines = $Output -split "\r?\n" | Where-Object { $_ -match '\(\d+ runs\) E\(max\) =' }
    foreach ($line in $lines) {
        $match = [regex]::Match($line, 'E\(max\)\s*=\s*([0-9.]+)\s+[^0-9\r\n]+\s*([0-9.]+)')
        if ($match.Success) {
            $results += [pscustomobject]@{
                estimate = [double]$match.Groups[1].Value
                half_width = [double]$match.Groups[2].Value
            }
        } elseif ($line -match 'E\(max\)\s*=\s*[^0-9]*0(?:\.0+)?(?:\s|$)') {
            $results += [pscustomobject]@{
                estimate = 0.0
                half_width = 0.0
            }
        } else {
            throw "Expectation result could not be parsed: $line"
        }
    }
    return $results
}

$bootstrapSource = Join-Path $repoRoot "framework\generated\bootstrap\Bootstrap_SMC.xml"
$registrationSource = Join-Path $repoRoot "framework\generated\registration\Registration_SMC.xml"
$observationSources = @{
    A = Join-Path $repoRoot "LwM2M Models\Level 3\Observation\Smc_Observation_Non_Non.xml"
    B = Join-Path $repoRoot "LwM2M Models\Level 3\Observation\Smc_Observation_OSCORE_Non.xml"
    C = Join-Path $repoRoot "LwM2M Models\Level 3\Observation\Smc_Observation_OSCORE_Retransmisssion.xml"
}

$configurations = @(
    [pscustomobject]@{ id = "A"; security = $false; retransmission = $false; max_retransmit = 0 },
    [pscustomobject]@{ id = "B"; security = $true; retransmission = $false; max_retransmit = 0 },
    [pscustomobject]@{ id = "C"; security = $true; retransmission = $true; max_retransmit = 4 }
)

$bootstrapQuery = Join-Path $queryDir "bootstrap.q"
$registrationQuery = Join-Path $queryDir "registration.q"
$observationQuery = Join-Path $queryDir "observation.q"
$observationRetransmissionQuery = Join-Path $queryDir "observation-retransmissions.q"
Write-Utf8NoBom $bootstrapQuery "Pr[<=21000;$Runs] (<> client_bootstrapped[0])`nE[<=21000;$Runs] (max: retransmission_count[0])`n"
Write-Utf8NoBom $registrationQuery "Pr[<=21000;$Runs] (<> client_registered[0])`nE[<=21000;$Runs] (max: retransmission_count[0])`n"
Write-Utf8NoBom $observationQuery "Pr[<=210000;$Runs] (<> notification_received[0] > 0)`nE[<=210000;$Runs] (max: notification_received[0])`nE[<=210000;$Runs] (max: ObservationHandler1.g)`n"
Write-Utf8NoBom $observationRetransmissionQuery "E[<=210000;$Runs] (max: retransmission_count[0])`n"

$rows = @()
foreach ($configuration in $configurations) {
    $id = $configuration.id

    $bootstrapModel = Join-Path $modelDir "bootstrap-$id.xml"
    New-OnboardingVariant $bootstrapSource $bootstrapModel $configuration.security $configuration.max_retransmit "bootstrap"
    $bootstrapOutput = Invoke-SmcRun "bootstrap-$id" $bootstrapModel $bootstrapQuery
    $bootstrapProbability = Get-Probability $bootstrapOutput
    $bootstrapExpectations = @(Get-Expectations $bootstrapOutput)
    $rows += [pscustomobject][ordered]@{
        phase = "Bootstrap"
        configuration = $id
        security_enabled = $configuration.security
        retransmission_enabled = $configuration.retransmission
        loss_probability = 0.03
        seed = $Seed
        runs = $Runs
        success_runs = $bootstrapProbability.success
        probability_lower = $bootstrapProbability.lower
        probability_upper = $bootstrapProbability.upper
        expected_received = ""
        expected_received_half_width = ""
        expected_max_gap = ""
        expected_max_gap_half_width = ""
        expected_retransmissions = $bootstrapExpectations[0].estimate
        expected_retransmissions_half_width = $bootstrapExpectations[0].half_width
        source_model = "framework/generated/bootstrap/Bootstrap_SMC.xml"
        generated_model = "models/bootstrap-$id.xml"
        raw_output = "raw/bootstrap-$id.txt"
    }

    $registrationModel = Join-Path $modelDir "registration-$id.xml"
    New-OnboardingVariant $registrationSource $registrationModel $configuration.security $configuration.max_retransmit "registration"
    $registrationOutput = Invoke-SmcRun "registration-$id" $registrationModel $registrationQuery
    $registrationProbability = Get-Probability $registrationOutput
    $registrationExpectations = @(Get-Expectations $registrationOutput)
    $rows += [pscustomobject][ordered]@{
        phase = "Registration"
        configuration = $id
        security_enabled = $configuration.security
        retransmission_enabled = $configuration.retransmission
        loss_probability = 0.03
        seed = $Seed
        runs = $Runs
        success_runs = $registrationProbability.success
        probability_lower = $registrationProbability.lower
        probability_upper = $registrationProbability.upper
        expected_received = ""
        expected_received_half_width = ""
        expected_max_gap = ""
        expected_max_gap_half_width = ""
        expected_retransmissions = $registrationExpectations[0].estimate
        expected_retransmissions_half_width = $registrationExpectations[0].half_width
        source_model = "framework/generated/registration/Registration_SMC.xml"
        generated_model = "models/registration-$id.xml"
        raw_output = "raw/registration-$id.txt"
    }

    $observationModel = Join-Path $modelDir "observation-$id.xml"
    New-ObservationVariant $observationSources[$id] $observationModel
    $observationOutput = Invoke-SmcRun "observation-$id" $observationModel $observationQuery
    $observationProbability = Get-Probability $observationOutput
    $observationExpectations = @(Get-Expectations $observationOutput)
    $observationGapEstimate = ""
    $observationGapHalfWidth = ""
    if ($observationExpectations.Count -ge 2) {
        $observationGapEstimate = $observationExpectations[1].estimate
        $observationGapHalfWidth = $observationExpectations[1].half_width
    }
    $retransmissionEstimate = 0.0
    $retransmissionHalfWidth = 0.0
    if ($id -eq "C") {
        # Keep this expectation in a separate fixed-seed run so its random stream
        # is independent of the preceding probability and throughput queries.
        $retransmissionOutput = Invoke-SmcRun "observation-C-retransmissions" $observationModel $observationRetransmissionQuery
        $retransmissionExpectation = @(Get-Expectations $retransmissionOutput)[0]
        $retransmissionEstimate = $retransmissionExpectation.estimate
        $retransmissionHalfWidth = $retransmissionExpectation.half_width
    }
    $rows += [pscustomobject][ordered]@{
        phase = "Observation"
        configuration = $id
        security_enabled = $configuration.security
        retransmission_enabled = $configuration.retransmission
        loss_probability = 0.03
        seed = $Seed
        runs = $Runs
        success_runs = $observationProbability.success
        probability_lower = $observationProbability.lower
        probability_upper = $observationProbability.upper
        expected_received = $observationExpectations[0].estimate
        expected_received_half_width = $observationExpectations[0].half_width
        expected_max_gap = $observationGapEstimate
        expected_max_gap_half_width = $observationGapHalfWidth
        expected_retransmissions = $retransmissionEstimate
        expected_retransmissions_half_width = $retransmissionHalfWidth
        source_model = $observationSources[$id].Substring($repoRoot.Length + 1).Replace("\", "/")
        generated_model = "models/observation-$id.xml"
        raw_output = "raw/observation-$id.txt"
    }
}

$summary = Join-Path $OutDir "summary.tsv"
$rows | Export-Csv -LiteralPath $summary -Delimiter "`t" -NoTypeInformation -Encoding UTF8

Write-Host "Wrote reproducible SMC comparison:"
Write-Host "  $summary"
$rows | Format-Table phase, configuration, success_runs, runs, probability_lower, probability_upper, expected_received, expected_retransmissions -AutoSize
