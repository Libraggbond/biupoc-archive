---
title: 'mediawiki-installer: MediaWiki - Installer Exposure'
cve: ''
severity: 高危
type: ''
vendor: mediawiki
product: mediawiki
published: '2026-12-04'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/mediawiki-installer.yaml
biupoc_url: https://poc.biu.life/ti/pm-w7vMxECkAeeWRnCrExHAPx4xNFA-bij-tmzmIxQqXPyD-8XlIQZu9JTvSzhbEBltfcs0H8_ybzhrjFM8afoA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/mediawiki-installer.yaml
---

# mediawiki-installer: MediaWiki - Installer Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pm-w7vMxECkAeeWRnCrExHAPx4xNFA-bij-tmzmIxQqXPyD-8XlIQZu9JTvSzhbEBltfcs0H8_ybzhrjFM8afoA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：mediawiki
- **收录日期**：2026-12-04
- **PoC 状态**：Public

## 描述

MediaWiki contains an installer exposure caused by the mw-config web installer staying reachable without authentication until LocalSettings.php is created, letting remote attackers finish the setup with SQLite and create the first administrator account.

## PoC

```yaml
id: mediawiki-installer

info:
  name: MediaWiki - Installer Exposure
  author: s4e-io
  severity: high
  description: |
    MediaWiki contains an installer exposure caused by the mw-config web installer staying reachable without authentication until LocalSettings.php is created, letting remote attackers finish the setup with SQLite and create the first administrator account.
  impact: |
    Attackers can take over an unconfigured wiki, leading to full control of its content, users and configuration.
  remediation: |
    Complete the installation and place LocalSettings.php, or restrict access to the site until setup is finished.
  reference:
    - https://www.mediawiki.org/wiki/Manual:Installing_MediaWiki
    - https://www.mediawiki.org/wiki/Manual:Config_script
  classification:
    cpe: cpe:2.3:a:mediawiki:mediawiki:*:*:*:*:*:*:*:*
  metadata:
    max-request: 2
    verified: true
    vendor: mediawiki
    product: mediawiki
    shodan-query: http.html:"LocalSettings.php not found"
    fofa-query: body="LocalSettings.php not found"
  tags: misconfig,exposure,install,mediawiki,vuln

flow: http(1) && http(2)

http:
  - raw:
      - |
        GET /index.php HTTP/1.1
        Host: {{Hostname}}

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains(content_type, "text/html")'
          - 'regex("<title>MediaWiki [0-9][^<]*</title>", body)'
          - 'contains_all(body, "LocalSettings.php not found.", "mw-config/index.php")'
        condition: and
        internal: true

  - raw:
      - |
        GET /mw-config/index.php HTTP/1.1
        Host: {{Hostname}}

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains(content_type, "text/html")'
          - 'regex("<title>[^<]*MediaWiki [0-9][^<]*</title>", body)'
          - 'contains_all(body, "name=\"LanguageRequestTime\"", "index.php?page=Language", "config-page-list")'
        condition: and

    extractors:
      - type: regex
        part: body
        group: 1
        regex:
          - '<title>[^<]*MediaWiki ([0-9][0-9a-z.-]*)'
# digest: 4a0a0047304502202087647a5e367d8a443155ea1f8196fd175265a07d570e16f28f4f4442deb947022100fe50b0e3123609cbebe24d5b4f83794a07c90bb39ea45772bca5da564b6ed7cb:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_mediawiki-installer-mediawiki-installer-exposure.yaml`](../../pocs/2026/2026_mediawiki-installer-mediawiki-installer-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/mediawiki-installer.yaml
