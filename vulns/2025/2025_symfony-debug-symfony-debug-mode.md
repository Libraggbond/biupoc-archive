---
title: 'symfony-debug: Symfony Debug Mode'
cve: ''
severity: 高危
type: ''
vendor: sensiolabs
product: symfony-debug
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/symfony/symfony-debug.yaml
biupoc_url: https://poc.biu.life/ti/Kuaq3HzlzVaR2damYDEqOrioSrXmJ1Aa72RenF8GIUSvSP0LJcbm5JfQrdJiaydc9rs
references:
- https://symfony.com/doc/2.x/components/debug.html
- https://symfony.com/doc/current/reference/configuration/debug.html
- https://github.com/symfony/debug
- https://packagist.org/packages/symfony/debug
- https://symfony.com/packages/debug-bundle
- https://www.acunetix.com/vulnerabilities/web/symfony-debug-mode-enabled-invicti-iast/
- https://symfony.com/doc/current/configuration/front_controllers_and_kernel.html#debug-mode
- https://blog.stackademic.com/best-tricks-for-debugging-symfony-applications-effectively-6573f5d2eedf
- https://symfonycasts.com/screencast/symfony/profiler
- https://www.tenable.com/plugins/was/113933
---

# symfony-debug: Symfony Debug Mode

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Kuaq3HzlzVaR2damYDEqOrioSrXmJ1Aa72RenF8GIUSvSP0LJcbm5JfQrdJiaydc9rs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：symfony-debug
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

A Symfony installations 'debug' interface is enabled, allowing the disclosure and possible execution of arbitrary code.

## PoC

```yaml
id: symfony-debug

info:
  name: Symfony Debug Mode
  author: organiccrap,pdteam
  severity: high
  description: A Symfony installations 'debug' interface is enabled, allowing the disclosure and possible execution of arbitrary code.
  reference:
    - https://github.com/synacktiv/eos
  classification:
    cpe: cpe:2.3:a:sensiolabs:symfony:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 4
    vendor: sensiolabs
    product: symfony
    shodan-query: http.html:"symfony Profiler"
  tags: symfony,debug,misconfig,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'
      - "{{BaseURL}}/admin_dev.php"
      - "{{BaseURL}}/index_dev.php"
      - "{{BaseURL}}/app_dev.php"

    stop-at-first-match: true

    matchers-condition: or
    matchers:
      - type: word
        part: header
        words:
          - 'x-debug-token-link:'
          - '/_profiler/'
        condition: and
        case-insensitive: true

      - type: word
        part: body
        words:
          - 'debug mode</a> is enabled.'
          - 'id="sfWebDebugSymfony"'
        condition: or
# digest: 490a00463044022070e20cfa4cb6d9ea2460026b40503b935e1cbe07dc01c3627a6bbf8cc03bd4b1022065688e1d800e94c4945b9b0c704e82b0ae5a4aca5411aca22e9091c7a47df6fe:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_symfony-debug-symfony-debug-mode.yaml`](../../pocs/2025/2025_symfony-debug-symfony-debug-mode.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/symfony/symfony-debug.yaml
- https://symfony.com/doc/2.x/components/debug.html
- https://symfony.com/doc/current/reference/configuration/debug.html
- https://github.com/symfony/debug
- https://packagist.org/packages/symfony/debug
- https://symfony.com/packages/debug-bundle
- https://www.acunetix.com/vulnerabilities/web/symfony-debug-mode-enabled-invicti-iast/
- https://symfony.com/doc/current/configuration/front_controllers_and_kernel.html#debug-mode
- https://blog.stackademic.com/best-tricks-for-debugging-symfony-applications-effectively-6573f5d2eedf
- https://symfonycasts.com/screencast/symfony/profiler
- https://www.tenable.com/plugins/was/113933
