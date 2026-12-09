---
title: 'gcloud-filestore-unrestricted-access: Filestore Instance Client Access Not Restricted by IP'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud-filestore-unrestricted-access
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/filestore/gcloud-filestore-unrestricted-access.yaml
biupoc_url: https://poc.biu.life/ti/Dj0Om19hZmNx78npKYDCdUQrwDGiBK5JeNx5Exp2Q0P1GuKk28chCNAocbCBKJ341ZH4VJpLl8P-t0rPRzaDhYB8y0P4IJ3uQbbEAD64Aw3d7qy4mz6nr2DYXN9Ht4NJ7Q
references:
- https://cve.imfht.com/poc_detail/844132cce4d15af6e1099d1d71a7bad127cfe4a0
- https://docs.cloud.google.com/filestore/docs/access-control
- https://www.binadox.com/blog/binadox-article-restrict-client-access/
- https://docs.cloud.google.com/filestore/docs/network-ip-requirements
- https://docs.cloud.google.com/filestore/docs/creating-instances#configure_ip-based_access_control
---

# gcloud-filestore-unrestricted-access: Filestore Instance Client Access Not Restricted by IP

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Dj0Om19hZmNx78npKYDCdUQrwDGiBK5JeNx5Exp2Q0P1GuKk28chCNAocbCBKJ341ZH4VJpLl8P-t0rPRzaDhYB8y0P4IJ3uQbbEAD64Aw3d7qy4mz6nr2DYXN9Ht4NJ7Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud-filestore-unrestricted-access
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that client access to your Google Cloud Filestore instances is limited to specific (trusted) IP addresses or IP address ranges in order to protect your data against unauthorized access. By default, Filestore instances provide full (root-level read/write) access to all clients within the same Google Cloud project and VPC network.

## PoC

```yaml
id: gcloud-filestore-unrestricted-access

info:
  name: Filestore Instance Client Access Not Restricted by IP
  author: princechaddha
  severity: medium
  description: |
    Ensure that client access to your Google Cloud Filestore instances is limited to specific (trusted) IP addresses or IP address ranges in order to protect your data against unauthorized access. By default, Filestore instances provide full (root-level read/write) access to all clients within the same Google Cloud project and VPC network.
  impact: |
    Granting untrusted clients access exposes Filestore instance data to unapproved access, modification, or deletion. Without IP-based access rules, any client in the same project and VPC can access the instance.
  remediation: |
    Configure IP-based access rules for your Filestore instances to restrict access to specific IP addresses or ranges. Once configured, any IP address or range not explicitly allowed will be denied access.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/Filestore/restrict-client-access.html
    - https://cloud.google.com/filestore/docs/access-control
  tags: cloud,devops,gcp,gcloud,filestore,security,networking,access-control,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let instance of iterate(template.instances)){
      instance = JSON.parse(instance)
      set("instanceName", instance.name)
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
      gcloud filestore instances list --project $projectId --format="json"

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
      gcloud filestore instances describe $instanceName --format="json(fileShares[].nfsExportOptions)"

    matchers:
      - type: word
        words:
          - "null"

    extractors:
      - type: dsl
        dsl:
          - '"Filestore instance " + instanceName + " in project " + projectId + " has unrestricted client access and is not limited to specific IP addresses"'
# digest: 4a0a00473045022015227977ae287e23e7ff3a7fe02ab1e22cb3f9452e7270651f2dba02685071890221009812ea9204d9da21ef99f129a3426fa9b6f8cb6dd1a5a1743f2b64f1fcb4d7fb:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-filestore-unrestricted-access-filestore-instance-client-access-not-restricted-by-ip.yaml`](../../pocs/2025/2025_gcloud-filestore-unrestricted-access-filestore-instance-client-access-not-restricted-by-ip.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/filestore/gcloud-filestore-unrestricted-access.yaml
- https://cve.imfht.com/poc_detail/844132cce4d15af6e1099d1d71a7bad127cfe4a0
- https://docs.cloud.google.com/filestore/docs/access-control
- https://www.binadox.com/blog/binadox-article-restrict-client-access/
- https://docs.cloud.google.com/filestore/docs/network-ip-requirements
- https://docs.cloud.google.com/filestore/docs/creating-instances#configure_ip-based_access_control
