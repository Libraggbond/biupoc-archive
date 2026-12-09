---
title: 'netrc: Netrc - Config File Discovery'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Netrc
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/netrc.yaml
biupoc_url: https://poc.biu.life/ti/guvF-lxn4cBTBdkYrG7HwBmGbzKkwXd56eKrGPGv4gmUM7oTTSKTXNikZnSoRa-uVYULDlLhI7Sq
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/netrc.yaml
- https://everything.curl.dev/usingcurl/netrc.html
- https://www.gnu.org/software/inetutils/manual/html_node/The-_002enetrc-file.html
- https://beaglesecurity.com/blog/vulnerability/netrc-config-file.html
- https://medium.com/@nadeesha/using-a-netrc-to-securely-store-remote-server-credentials-8052f613b941
- https://stackoverflow.com/questions/6031214/git-how-to-use-netrc-file-on-windows-to-save-user-and-password
- https://www.labkey.org/Documentation/wiki-page.view?name=netrc
- https://help.puppet.com/pe/2025.10/topics/install_nix_agents_create_and_configure_netrc_file.htm
- https://nsidc.org/data/user-resources/help-center/creating-netrc-file-earthdata-login
---

# netrc: Netrc - Config File Discovery

> 数据来源：[BiuPoC](https://poc.biu.life/ti/guvF-lxn4cBTBdkYrG7HwBmGbzKkwXd56eKrGPGv4gmUM7oTTSKTXNikZnSoRa-uVYULDlLhI7Sq) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Netrc
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Netrc configuration file was discovered.

## PoC

```yaml
id: netrc

info:
  name: Netrc - Config File Discovery
  author: geeknik
  severity: high
  description: Netrc configuration file was discovered.
  reference:
    - https://www.gnu.org/software/inetutils/manual/html_node/The-_002enetrc-file.html
  metadata:
    max-request: 2
  tags: netrc,config,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/.netrc"
      - "{{BaseURL}}/_netrc"

    matchers-condition: and
    matchers:
      - type: status
        status:
          - 200

      - type: regex
        regex:
          - "machine [0-9A-Za-z](?:(?:[0-9A-Za-z]|-){0,61}[0-9A-Za-z])?(?:\\.[0-9A-Za-z](?:(?:[0-9A-Za-z]|-){0,61}[0-9A-Za-z])?)*\\.?"

      - type: word
        words:
          - "login "
          - "password "
        condition: and

      - type: word
        part: header
        words:
          - "text/html"
        negative: true

    extractors:
      - type: regex
        part: body
        regex:
          - "machine [0-9A-Za-z](?:(?:[0-9A-Za-z]|-){0,61}[0-9A-Za-z])?(?:\\.[0-9A-Za-z](?:(?:[0-9A-Za-z]|-){0,61}[0-9A-Za-z])?)*\\.?"
# digest: 490a0046304402201e6dab24e7b7c068e2bac2a3e673a35b66275d6e9d26493ae5082cb0238d11ad02203e743507813cb388466c7634bf24ecdcd9c57ce4fa6ce61d7a2fd1dd2dd932e7:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_netrc-netrc-config-file-discovery.yaml`](../../pocs/2025/2025_netrc-netrc-config-file-discovery.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/netrc.yaml
- https://everything.curl.dev/usingcurl/netrc.html
- https://www.gnu.org/software/inetutils/manual/html_node/The-_002enetrc-file.html
- https://beaglesecurity.com/blog/vulnerability/netrc-config-file.html
- https://medium.com/@nadeesha/using-a-netrc-to-securely-store-remote-server-credentials-8052f613b941
- https://stackoverflow.com/questions/6031214/git-how-to-use-netrc-file-on-windows-to-save-user-and-password
- https://www.labkey.org/Documentation/wiki-page.view?name=netrc
- https://help.puppet.com/pe/2025.10/topics/install_nix_agents_create_and_configure_netrc_file.htm
- https://nsidc.org/data/user-resources/help-center/creating-netrc-file-earthdata-login
