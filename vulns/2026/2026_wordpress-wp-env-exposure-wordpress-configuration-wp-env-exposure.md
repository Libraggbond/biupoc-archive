---
title: 'wordpress-wp-env-exposure: WordPress Configuration wp-env - Exposure'
cve: ''
severity: 低危
type: ''
vendor: wordpress
product: wordpress
published: '2026-01-24'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/wordpress-wp-env-exposure.yaml
biupoc_url: https://poc.biu.life/ti/hLUybTnrDNMxYIRTQQnTVOd3vM88laldEDgrZSrr-HNYpgIlbovC_LrWN2EIIljriDC0U4a5LMPpgBNVbUtloc4hOl4m_MYQ0dZMsExOlg
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/wordpress-wp-env-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/wordpress-configuration-wp-env-exposure_28698
- https://s4e.io/tools/wordpress-configuration-wp-env-exposure-detection-scanner
- https://changes.detectify.com/en/now-testing-for-the-following-vulnerabilities-jWjKrjq0
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://developer.wordpress.org/block-editor/getting-started/devenv/get-started-with-wp-env/
- https://developer.wordpress.org/block-editor/reference-guides/packages/packages-env/
- https://adatosystems.com/2023/12/26/setting-up-a-wordpress-test-environment-with-wp-env/
- https://pluginmachine.com/using-wordpress-env-for-docker-based-local-development/
- https://cve.imfht.com/poc_detail/76601b23c56c6bceca1f4cafba939e098bd8f6c7
---

# wordpress-wp-env-exposure: WordPress Configuration wp-env - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hLUybTnrDNMxYIRTQQnTVOd3vM88laldEDgrZSrr-HNYpgIlbovC_LrWN2EIIljriDC0U4a5LMPpgBNVbUtloc4hOl4m_MYQ0dZMsExOlg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：wordpress
- **收录日期**：2026-01-24
- **PoC 状态**：Public

## 描述

Detected the WordPress wp-env.json configuration file publicly accessible, potentially revealing the PHP version, installed plugins, themes, and development environment details.

## PoC

```yaml
id: wordpress-wp-env-exposure

info:
  name: WordPress Configuration wp-env - Exposure
  author: 0x_Akoko
  severity: low
  description: |
    Detected the WordPress wp-env.json configuration file publicly accessible, potentially revealing the PHP version, installed plugins, themes, and development environment details.
  reference:
    - https://developer.wordpress.org/block-editor/reference-guides/packages/packages-env/
  metadata:
    verified: true
    max-request: 1
  tags: wp,wordpress,config,exposure,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/.wp-env.json"

    matchers-condition: and
    matchers:
      - type: dsl
        dsl:
          - "status_code == 200"
          - "len(body) > 10"
          - "contains(content_type, 'application/json')"
        condition: and

      - type: word
        part: body
        words:
          - '"phpVersion"'
          - '"plugins"'
          - '"themes"'
        condition: and
# digest: 4b0a00483046022100f1d94b6aa2ff9378750785220989778d50af3628aff0bb1578cabeca8a8ffa5e022100b33feced469704b6a4d104954227cdda0e559ad7129efa1f879c43f01f001c21:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_wordpress-wp-env-exposure-wordpress-configuration-wp-env-exposure.yaml`](../../pocs/2026/2026_wordpress-wp-env-exposure-wordpress-configuration-wp-env-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/wordpress-wp-env-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/wordpress-configuration-wp-env-exposure_28698
- https://s4e.io/tools/wordpress-configuration-wp-env-exposure-detection-scanner
- https://changes.detectify.com/en/now-testing-for-the-following-vulnerabilities-jWjKrjq0
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://developer.wordpress.org/block-editor/getting-started/devenv/get-started-with-wp-env/
- https://developer.wordpress.org/block-editor/reference-guides/packages/packages-env/
- https://adatosystems.com/2023/12/26/setting-up-a-wordpress-test-environment-with-wp-env/
- https://pluginmachine.com/using-wordpress-env-for-docker-based-local-development/
- https://cve.imfht.com/poc_detail/76601b23c56c6bceca1f4cafba939e098bd8f6c7
