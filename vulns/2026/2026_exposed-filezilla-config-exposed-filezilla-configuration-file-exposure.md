---
title: 'exposed-filezilla-config: Exposed FileZilla Configuration File - Exposure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: filezilla
published: '2026-01-27'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/exposed-filezilla-config.yaml
biupoc_url: https://poc.biu.life/ti/4ExABNfxaWizIae3GxFYAKmhUT97JD0oyv2l64KRp9pSrh3IeIyWavNbM7wd2yKtlNs7fZ9GaNT3xx19taF5fMq-iMEyCJP2uwPjPZDg4g
references:
- https://pentest-tools.com/vulnerabilities-exploits/exposed-filezilla-configuration-file-exposure_28728
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.9
- https://cve.imfht.com/poc_detail/c57bdfddbacfb31101f43cd9545db6c13262e4a4
- https://github.com/projectdiscovery/nuclei-templates
- https://blog.sucuri.net/2012/11/psa-sftpftp-password-exposure-via-sftp-config-json.html
---

# exposed-filezilla-config: Exposed FileZilla Configuration File - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4ExABNfxaWizIae3GxFYAKmhUT97JD0oyv2l64KRp9pSrh3IeIyWavNbM7wd2yKtlNs7fZ9GaNT3xx19taF5fMq-iMEyCJP2uwPjPZDg4g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：filezilla
- **收录日期**：2026-01-27
- **PoC 状态**：Public

## 描述

Detected publicly accessible FileZilla client configuration files (sitemanager.xml, recentservers.xml, filezilla.xml).

## PoC

```yaml
id: exposed-filezilla-config

info:
  name: Exposed FileZilla Configuration File - Exposure
  author: pussycat0x
  severity: medium
  description: |
    Detected publicly accessible FileZilla client configuration files (sitemanager.xml, recentservers.xml, filezilla.xml).
  reference:
    - https://wiki.filezilla-project.org/Xml_files
  metadata:
    verified: true
    max-request: 4
  tags: exposure,config,filezilla,ftp,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/files/FileZilla.xml"
      - "{{BaseURL}}/recentservers.xml"
      - "{{BaseURL}}/filezilla.xml"

    stop-at-first-match: true

    matchers:
      - type: dsl
        dsl:
          - "status_code == 200"
          - "contains_all(body, '<filezilla','<User>','<Pass>','<Logontype>')"
        condition: and
# digest: 4b0a00483046022100c843f183a5023054cfd58ab24ea03b1c324fcf55097208765fd640271a94e5f9022100cc8ced8f0959e7888ff29dbbb2a40982ff84c43722b3ffc45796f1ed310f385e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_exposed-filezilla-config-exposed-filezilla-configuration-file-exposure.yaml`](../../pocs/2026/2026_exposed-filezilla-config-exposed-filezilla-configuration-file-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/exposed-filezilla-config.yaml
- https://pentest-tools.com/vulnerabilities-exploits/exposed-filezilla-configuration-file-exposure_28728
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.9
- https://cve.imfht.com/poc_detail/c57bdfddbacfb31101f43cd9545db6c13262e4a4
- https://github.com/projectdiscovery/nuclei-templates
- https://blog.sucuri.net/2012/11/psa-sftpftp-password-exposure-via-sftp-config-json.html
