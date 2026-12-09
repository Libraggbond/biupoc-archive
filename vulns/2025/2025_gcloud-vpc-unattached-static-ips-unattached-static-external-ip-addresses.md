---
title: 'gcloud-vpc-unattached-static-ips: Unattached Static External IP Addresses'
cve: ''
severity: 低危
type: ''
vendor: ''
product: gcloud vpc unattached static ips
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vpc/gcloud-vpc-unattached-static-ips.yaml
biupoc_url: https://poc.biu.life/ti/V7PF4M2LFDwl6s38KRwUho8qEIsYkjMozd1Ga0LCfXynCIh7g-nuAant_zBeSPyJlm9N8gkKEvobUE2zc2S0lmgWheDu_19hZB0gZWjqd7g2m4TIBLI
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vpc/gcloud-vpc-unattached-static-ips.yaml
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudVPC/unattached-static-ip-address.html
- https://www.binadox.com/blog/binadox-article-unattached-static-ip-address/
- https://www.blinkops.com/blog/finding-and-removing-unattached-gcp-external-ip-addresses
- https://docs.cloud.google.com/compute/docs/ip-addresses/configure-static-external-ip-address
- https://docs.cloud.google.com/vpc/docs/reserve-static-external-ip-address
- https://oneuptime.com/blog/post/2026-02-17-how-to-configure-a-compute-engine-vm-to-use-a-static-external-ip-address/view
---

# gcloud-vpc-unattached-static-ips: Unattached Static External IP Addresses

> 数据来源：[BiuPoC](https://poc.biu.life/ti/V7PF4M2LFDwl6s38KRwUho8qEIsYkjMozd1Ga0LCfXynCIh7g-nuAant_zBeSPyJlm9N8gkKEvobUE2zc2S0lmgWheDu_19hZB0gZWjqd7g2m4TIBLI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：gcloud vpc unattached static ips
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Identify and release any unattached (unused) static external IP addresses from your Google Cloud Platform (GCP) project in order to lower the cost of your cloud bill. A static external IP address is an IP address that is reserved for your GCP project until you decide to release it. Google Cloud considers a static external IP address as in use if it's associated with a virtual machine (VM) instance, whether the VM instance is running or stopped.

## PoC

```yaml
id: gcloud-vpc-unattached-static-ips

info:
  name: Unattached Static External IP Addresses
  author: princechaddha
  severity: low
  description: |
    Identify and release any unattached (unused) static external IP addresses from your Google Cloud Platform (GCP) project in order to lower the cost of your cloud bill. A static external IP address is an IP address that is reserved for your GCP project until you decide to release it. Google Cloud considers a static external IP address as in use if it's associated with a virtual machine (VM) instance, whether the VM instance is running or stopped.
  impact: |
    Google Cloud charges for static IP addresses that are not attached to virtual machines (VM) instances or load balancers. If you reserve a static external IP address and do not assign it to a resource such as a VM instance or a forwarding rule, you will be charged at a higher rate than for static and ephemeral external IP addresses that are in use.
  remediation: |
    Release unused static external IP addresses using the 'gcloud compute addresses delete' command with the appropriate region and address name parameters. Example: gcloud compute addresses delete ADDRESS_NAME --region=REGION --project=PROJECT_ID
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/VPC/unattached-static-ip-address.html
    - https://cloud.google.com/compute/docs/ip-addresses/reserve-static-external-ip-address
  tags: cloud,devops,gcp,gcloud,vpc,networking,cost-optimization,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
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
      gcloud compute addresses describe cc-production-instance-static-ip --region=us-central1 --project=$projectId --format="json(name,region,status)"

    matchers:
      - type: word
        words:
          - "RESERVED"

    extractors:
      - type: dsl
        dsl:
          - '"Project " + projectId + " has an unattached static IP address in region us-central1"'
# digest: 4a0a00473045022100ced4bc0753baf3638cb94161ef75f4273e9b1b0bf1ab6ba17c206a3b23ba6ff502200c662e529a10ece7d05285439d68fa6cea42ba0dc22ba53145fbf1de3aa71ae8:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-vpc-unattached-static-ips-unattached-static-external-ip-addresses.yaml`](../../pocs/2025/2025_gcloud-vpc-unattached-static-ips-unattached-static-external-ip-addresses.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vpc/gcloud-vpc-unattached-static-ips.yaml
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudVPC/unattached-static-ip-address.html
- https://www.binadox.com/blog/binadox-article-unattached-static-ip-address/
- https://www.blinkops.com/blog/finding-and-removing-unattached-gcp-external-ip-addresses
- https://docs.cloud.google.com/compute/docs/ip-addresses/configure-static-external-ip-address
- https://docs.cloud.google.com/vpc/docs/reserve-static-external-ip-address
- https://oneuptime.com/blog/post/2026-02-17-how-to-configure-a-compute-engine-vm-to-use-a-static-external-ip-address/view
