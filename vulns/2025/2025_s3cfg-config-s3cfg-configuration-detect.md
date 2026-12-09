---
title: 's3cfg-config: S3CFG Configuration - Detect'
cve: ''
severity: 高危
type: ''
vendor: ''
product: s3cfg config
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/s3cfg-config.yaml
biupoc_url: https://poc.biu.life/ti/Xyj6LdAGmj5FCTjBsM7EmXyr6ZTn9dTrsnrRfQVu5EW4_PVuN2rCk-e0lOVxbVQTOumNwlPRYGNiMwH87Uo
references:
- https://www.scribd.com/document/750003702/nykaa
- https://s3tools.org/kb/item14.htm
- https://github.com/s3tools/s3cmd/issues/1029
- https://docs.riak.com/riak/cs/latest/cookbooks/configuration/s3-client/index.html
- https://knowledgebase.eo-lab.org/en/latest/s3/Configuration-files-for-s3cmd-command-on-EO-Lab.html
- https://stackoverflow.com/questions/38622898/configuring-s3cmd-non-interactively-through-bash-script
- https://supermarket.chef.io/cookbooks/s3cfg
- https://docs.digitalocean.com/products/spaces/reference/s3cmd/
- https://techdocs.akamai.com/cloud-computing/docs/using-s3cmd-with-object-storage
- https://kb.netapp.com/on-prem/ontap/da/S3/S3-KBs/How_to_create_a_S3cmd_client_config_file_for_ONTAP_S3_server
---

# s3cfg-config: S3CFG Configuration - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Xyj6LdAGmj5FCTjBsM7EmXyr6ZTn9dTrsnrRfQVu5EW4_PVuN2rCk-e0lOVxbVQTOumNwlPRYGNiMwH87Uo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：s3cfg config
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

S3CFG configuration file was detected.

## PoC

```yaml
id: s3cfg-config

info:
  name: S3CFG Configuration - Detect
  author: geeknik,DhiyaneshDK
  severity: high
  description: S3CFG configuration file was detected.
  reference:
    - https://s3tools.org/kb/item14.htm
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N
    cvss-score: 7.5
    cwe-id: CWE-200
  metadata:
    max-request: 1
  tags: amazon,s3,exposure,config,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/.s3cfg"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "access_key"
          - "bucket_location"
          - "secret_key"
        condition: and

      - type: word
        part: header
        words:
          - "text/plain"

      - type: status
        status:
          - 200
# digest: 4a0a0047304502207fa3621251c70f900bf6f654a5dd1dd6ca7d4ffdce291fde4a7283bb6c671f57022100800e9ed21179611d2462ab4d6e680ab3f9c57c3ec2586fa0846a978bfb080a14:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_s3cfg-config-s3cfg-configuration-detect.yaml`](../../pocs/2025/2025_s3cfg-config-s3cfg-configuration-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/s3cfg-config.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://s3tools.org/kb/item14.htm
- https://github.com/s3tools/s3cmd/issues/1029
- https://docs.riak.com/riak/cs/latest/cookbooks/configuration/s3-client/index.html
- https://knowledgebase.eo-lab.org/en/latest/s3/Configuration-files-for-s3cmd-command-on-EO-Lab.html
- https://stackoverflow.com/questions/38622898/configuring-s3cmd-non-interactively-through-bash-script
- https://supermarket.chef.io/cookbooks/s3cfg
- https://docs.digitalocean.com/products/spaces/reference/s3cmd/
- https://techdocs.akamai.com/cloud-computing/docs/using-s3cmd-with-object-storage
- https://kb.netapp.com/on-prem/ontap/da/S3/S3-KBs/How_to_create_a_S3cmd_client_config_file_for_ONTAP_S3_server
