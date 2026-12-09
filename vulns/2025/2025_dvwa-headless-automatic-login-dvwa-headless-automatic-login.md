---
title: 'dvwa-headless-automatic-login: DVWA Headless Automatic Login'
cve: ''
severity: 高危
type: ''
vendor: ''
product: dvwa-headless-automatic-login
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/headless/dvwa-headless-automatic-login.yaml
biupoc_url: https://poc.biu.life/ti/cXsyl12q5UVoJFp1rqQzosEom0KGdw-uTm5GpNzUci7T_bTarJmuo64nKZA6QEwaIY8PTWjnmAkDVitcQCXnf-24IDUowA
references:
- https://docs.projectdiscovery.io/templates/protocols/headless
- https://nuclei.mintlify.app/template-guide/headless
- https://github.com/projectdiscovery/nuclei/issues/2389
- https://github.com/projectdiscovery/nuclei/issues/2328
- https://x7peeps.com/%E5%B7%A5%E5%85%B7/%E6%B8%97%E9%80%8F%E5%B7%A5%E5%85%B7/%E6%BC%8F%E6%B4%9E%E9%AA%8C%E8%AF%81%E5%B7%A5%E5%85%B7/nuclei%E5%AE%98%E6%96%B9%E6%A8%A1%E7%89%88%E7%BC%96%E5%86%99%E4%B8%AD%E6%96%87%E5%BD%92%E6%A1%A3/index.html
---

# dvwa-headless-automatic-login: DVWA Headless Automatic Login

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cXsyl12q5UVoJFp1rqQzosEom0KGdw-uTm5GpNzUci7T_bTarJmuo64nKZA6QEwaIY8PTWjnmAkDVitcQCXnf-24IDUowA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：dvwa-headless-automatic-login
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: dvwa-headless-automatic-login

info:
  name: DVWA Headless Automatic Login
  author: pdteam
  severity: high
  tags: headless,dvwa,vuln

headless:
  - steps:
      - args:
          url: "{{BaseURL}}/login.php"
        action: navigate

      - action: waitload

      - args:
          by: x
          xpath: /html/body/div/div[2]/form/fieldset/input
        action: click

      - action: waitload

      - args:
          by: x
          value: admin
          xpath: /html/body/div/div[2]/form/fieldset/input
        action: text

      - args:
          by: x
          xpath: /html/body/div/div[2]/form/fieldset/input[2]
        action: click

      - action: waitload

      - args:
          by: x
          value: password
          xpath: /html/body/div/div[2]/form/fieldset/input[2]
        action: text

      - args:
          by: x
          xpath: /html/body/div/div[2]/form/fieldset/p/input
        action: click

      - action: waitload

    matchers-condition: or
    matchers:
      - part: resp
        type: word
        words:
          - "You have logged in as"

      - part: resp
        type: word
        words:
          - "First time using DVWA"
# digest: 4a0a0047304502203f167fa66217ad1548152a7f7257b78eddf2ef3e6412885c5592acef1b3d06f30221008696188b61504cba10895da2637cc40d3a056800ba4684a135d1698f06fd4787:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_dvwa-headless-automatic-login-dvwa-headless-automatic-login.yaml`](../../pocs/2025/2025_dvwa-headless-automatic-login-dvwa-headless-automatic-login.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/headless/dvwa-headless-automatic-login.yaml
- https://docs.projectdiscovery.io/templates/protocols/headless
- https://nuclei.mintlify.app/template-guide/headless
- https://github.com/projectdiscovery/nuclei/issues/2389
- https://github.com/projectdiscovery/nuclei/issues/2328
- https://x7peeps.com/%E5%B7%A5%E5%85%B7/%E6%B8%97%E9%80%8F%E5%B7%A5%E5%85%B7/%E6%BC%8F%E6%B4%9E%E9%AA%8C%E8%AF%81%E5%B7%A5%E5%85%B7/nuclei%E5%AE%98%E6%96%B9%E6%A8%A1%E7%89%88%E7%BC%96%E5%86%99%E4%B8%AD%E6%96%87%E5%BD%92%E6%A1%A3/index.html
