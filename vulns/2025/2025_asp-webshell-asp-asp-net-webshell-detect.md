---
title: 'asp-webshell: ASP/ASP.NET Webshell - Detect'
cve: ''
severity: 高危
type: ''
vendor: ''
product: asp-webshell
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/webshell/asp-webshell.yaml
biupoc_url: https://poc.biu.life/ti/tUACjCOX1RaYpB7hi3mNOBeigYXh4QVfyfGqN11pmNuozg3ngBJ-DV1XKs2L1ZMaS_cPQLRUCYjU0BcV
references:
- https://github.com/tennc/webshell/blob/master/asp/webshell.asp
- https://www.trendmicro.com/en_us/research/21/a/targeted-attack-using-chopper-aspx-web-shell-exposed-via-managed.html
- https://www.sciencedirect.com/science/article/pii/S1877705811065179/pdf?md5=ada774174864374e3c200e3dce3473cf&pid=1-s2.0-S1877705811065179-main.pdf
- https://www.reddit.com/r/AskNetsec/comments/3byw73/what_is_a_good_webshell_for_aspnet_not_backdoored/
- https://www.group-ib.com/resources/knowledge-hub/web-shell/
- https://github.com/xl7dev/WebShell/blob/master/Aspx/awen%20asp.net%20webshell.aspx
- https://wazuh.com/blog/web-shell-attack-detection-with-wazuh/
- https://www.mdsec.co.uk/2020/10/covert-web-shells-in-net-with-read-only-web-paths/
- https://www.blumira.com/blog/how-to-detect-web-shells
- https://www.diva-portal.org/smash/get/diva2:1479307/FULLTEXT02.pdf
- https://github.com/SecWiki/WebShell-2/blob/master/Aspx/awen%20asp.net%20webshell.aspx
- https://www.microsoft.com/en-us/wdsi/threats/threat-search?query=Backdoor:ASP/WebShell
- https://www.researchgate.net/publication/257723862_Design_of_Software_to_Search_ASP_Web_Shell
- https://redcanary.com/threat-detection-report/trends/webshells/
---

# asp-webshell: ASP/ASP.NET Webshell - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tUACjCOX1RaYpB7hi3mNOBeigYXh4QVfyfGqN11pmNuozg3ngBJ-DV1XKs2L1ZMaS_cPQLRUCYjU0BcV) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：asp-webshell
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: asp-webshell

info:
  name: ASP/ASP.NET Webshell - Detect
  author: lu4nx
  severity: high
  reference:
    - https://github.com/tennc/webshell/tree/master/aspx
    - https://github.com/tennc/webshell/tree/master/asp
    - https://www.rapid7.com/blog/post/2016/12/14/webshells-101/
  metadata:
    verified: true
  tags: asp,aspx,file,webshell
file:
  - extensions:
      - asp
      - asa
      - aspx
      - ashx
      - asmx
      - asax

    extractors:
      - type: regex
        regex:
          - '(?i)(eval)'
          - '(?i)(eval|execute)\('
          - '(?i)wscript.shell'
          - '(?i)ExecuteStatement'
          - '(?i)cmd.exe'
          - '(?i)mmshell'
          - '(?i)GetCmd'
# digest: 4b0a00483046022100c2546fdb688243d1cf7b3f15599e3490494a736dcf365fbed785660e197ad399022100dcb829f608adfb1e699588a6984a293fa4c2acb596ca0b90b92bda2fa6150ac8:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_asp-webshell-asp-asp-net-webshell-detect.yaml`](../../pocs/2025/2025_asp-webshell-asp-asp-net-webshell-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/webshell/asp-webshell.yaml
- https://github.com/tennc/webshell/blob/master/asp/webshell.asp
- https://www.trendmicro.com/en_us/research/21/a/targeted-attack-using-chopper-aspx-web-shell-exposed-via-managed.html
- https://www.sciencedirect.com/science/article/pii/S1877705811065179/pdf?md5=ada774174864374e3c200e3dce3473cf&pid=1-s2.0-S1877705811065179-main.pdf
- https://www.reddit.com/r/AskNetsec/comments/3byw73/what_is_a_good_webshell_for_aspnet_not_backdoored/
- https://www.group-ib.com/resources/knowledge-hub/web-shell/
- https://github.com/xl7dev/WebShell/blob/master/Aspx/awen%20asp.net%20webshell.aspx
- https://wazuh.com/blog/web-shell-attack-detection-with-wazuh/
- https://www.mdsec.co.uk/2020/10/covert-web-shells-in-net-with-read-only-web-paths/
- https://www.blumira.com/blog/how-to-detect-web-shells
- https://www.diva-portal.org/smash/get/diva2:1479307/FULLTEXT02.pdf
- https://github.com/SecWiki/WebShell-2/blob/master/Aspx/awen%20asp.net%20webshell.aspx
- https://www.microsoft.com/en-us/wdsi/threats/threat-search?query=Backdoor:ASP/WebShell
- https://www.researchgate.net/publication/257723862_Design_of_Software_to_Search_ASP_Web_Shell
- https://redcanary.com/threat-detection-report/trends/webshells/
