---
title: 'gcloud-vm-project-ssh-keys-enabled: Block Project-Wide SSH Keys Not Enabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud-vm-project-ssh-keys-enabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/compute/gcloud-vm-project-ssh-keys-enabled.yaml
biupoc_url: https://poc.biu.life/ti/tGgUl5Dm3xtmdPgMk13QB1tiIZG9BEcpkN4D--xeLFxZGBQA5gEgDq07oyxHz217daAwiyawpvCMuS_G49j6BYqtJfUW6s42VsUUFt-F0rwcNIHJevNP5FY
references:
- https://docs.cloud.google.com/compute/docs/connect/restrict-ssh-keys
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ComputeEngine/enable-block-project-wide-ssh-keys.html
- https://stackoverflow.com/questions/68528911/how-to-enable-block-project-wide-ssh-keys-in-gcp-using-terraform
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v1.3.0_L1.audit:0e65fd71a2747a969cd30d3f06eeafd6
- https://orca.security/resources/blog/vm-instance-with-block-project-wide-ssh-keys-disabled/
- https://xebia.com/blog/secure-your-compute-engine-by-blocking-project-wide-ssh-keys/
- https://shopify.engineering/managing-google-cloud-platform-project-wide-ssh-keys
- https://securitylabs.datadoghq.com/cloud-security-atlas/vulnerabilities/gcp-instance-allowing-project-wide-ssh-keys/
- https://turbot.com/guardrails/guardrails/blog/2021/03/blocking-project-wide-ssh-keys
- https://hub.prowler.com/check/compute_instance_block_project_wide_ssh_keys_disabled
---

# gcloud-vm-project-ssh-keys-enabled: Block Project-Wide SSH Keys Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tGgUl5Dm3xtmdPgMk13QB1tiIZG9BEcpkN4D--xeLFxZGBQA5gEgDq07oyxHz217daAwiyawpvCMuS_G49j6BYqtJfUW6s42VsUUFt-F0rwcNIHJevNP5FY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud-vm-project-ssh-keys-enabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Google Compute Engine instances are configured to ignore GCP project-wide (shared) public SSH keys and use instance-level SSH keys instead. Project-wide SSH keys can be used to log in to all the VM instances running inside a GCP project. While project-wide SSH keys can ease SSH key management, if compromised, they pose a security risk which can impact all VM instances within the project.

## PoC

```yaml
id: gcloud-vm-project-ssh-keys-enabled

info:
  name: Block Project-Wide SSH Keys Not Enabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that your Google Compute Engine instances are configured to ignore GCP project-wide (shared) public SSH keys and use instance-level SSH keys instead. Project-wide SSH keys can be used to log in to all the VM instances running inside a GCP project. While project-wide SSH keys can ease SSH key management, if compromised, they pose a security risk which can impact all VM instances within the project.
  impact: |
    Using project-wide SSH keys increases the attack surface - if compromised, an attacker could gain access to all VM instances in the project instead of just a single instance.
  remediation: |
    Enable "Block Project-Wide SSH Keys" feature for your VM instances and configure instance-specific SSH keys instead. This limits the impact if any single key is compromised.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/ComputeEngine/enable-block-project-wide-ssh-keys.html
    - https://cloud.google.com/compute/docs/instances/adding-removing-ssh-keys
  tags: cloud,devops,gcp,gcloud,compute,security,ssh,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let instance of iterate(template.instances)){
      instance = JSON.parse(instance)
      set("instanceName", instance.name)
      set("zone", instance.zone)
      code(3)
    }
  }

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      gcloud projects list --format="json(projectId)"

    extractors:
      - type: json
        name: projectIds
        internal: true
        json:
          - '.[].projectId'

  - engine:
      - sh
      - bash
    source: |
      gcloud compute instances list --project $projectId --format="json(name,zone.basename())"

    extractors:
      - type: json
        name: instances
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      gcloud compute instances describe $instanceName --zone $zone --project $projectId --format="json(metadata.items)"

    matchers:
      - type: word
        words:
          - "null"

    extractors:
      - type: dsl
        dsl:
          - '"VM instance " + instanceName + " in zone " + zone + " of project " + projectId + " is not configured to block project-wide SSH keys"'
# digest: 490a0046304402207f53624c0d249b3aac27bf5fb31e65c05aec746010620bd810326b22598254f00220109787c755180220327be63e40bf99f95211d459a00abb5adb61d89e9b55afa1:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-vm-project-ssh-keys-enabled-block-project-wide-ssh-keys-not-enabled.yaml`](../../pocs/2025/2025_gcloud-vm-project-ssh-keys-enabled-block-project-wide-ssh-keys-not-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/compute/gcloud-vm-project-ssh-keys-enabled.yaml
- https://docs.cloud.google.com/compute/docs/connect/restrict-ssh-keys
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ComputeEngine/enable-block-project-wide-ssh-keys.html
- https://stackoverflow.com/questions/68528911/how-to-enable-block-project-wide-ssh-keys-in-gcp-using-terraform
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v1.3.0_L1.audit:0e65fd71a2747a969cd30d3f06eeafd6
- https://orca.security/resources/blog/vm-instance-with-block-project-wide-ssh-keys-disabled/
- https://xebia.com/blog/secure-your-compute-engine-by-blocking-project-wide-ssh-keys/
- https://shopify.engineering/managing-google-cloud-platform-project-wide-ssh-keys
- https://securitylabs.datadoghq.com/cloud-security-atlas/vulnerabilities/gcp-instance-allowing-project-wide-ssh-keys/
- https://turbot.com/guardrails/guardrails/blog/2021/03/blocking-project-wide-ssh-keys
- https://hub.prowler.com/check/compute_instance_block_project_wide_ssh_keys_disabled
