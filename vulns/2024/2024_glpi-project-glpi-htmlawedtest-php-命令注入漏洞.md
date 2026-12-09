---
title: GLPI-Project GLPI htmLawedTest.php 命令注入漏洞
cve: ''
severity: 高危
type: Injection
vendor: glpi-project
product: GLPI
published: '2024-02-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/EDPa6nL-RLicG_Hir0HEuk39vpw2XzlqnTzcaicZirDAxS3ChqqnckFI2UIdgO2bOU07AkIskvrzw3z3gsvIfSbySsURt_D6Tpw3GW4
references:
- https://github.com/glpi-project/glpi/security/advisories/GHSA-c5gx-789q-5pcr
- https://raw.githubusercontent.com/rapid7/metasploit-framework/master/modules/exploits/linux/http/glpi_htmlawed_php_injection.rb
- https://sploitus.com/exploit?id=MSF:EXPLOIT-LINUX-HTTP-GLPI_HTMLAWED_PHP_INJECTION-
- https://stack.chaitin.com/vuldb/detail/71e4d8de-28ec-41e2-a373-e2d773509978
- https://www.cert.ssi.gouv.fr/alerte/CERTFR-2022-ALE-010/
- https://packetstormsecurity.com/files/169501/GLPI-10.0.2-Command-Injection.html
- https://vulnerability.circl.lu/vuln/CVE-2022-35914
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:CTS:GLPI-HTMLLAWEDTEST-RCE.html
- https://github.com/Orange-Cyberdefense/CVE-repository/
- https://github.com/cosad3s/CVE-2022-35914-poc
---

# GLPI-Project GLPI htmLawedTest.php 命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/EDPa6nL-RLicG_Hir0HEuk39vpw2XzlqnTzcaicZirDAxS3ChqqnckFI2UIdgO2bOU07AkIskvrzw3z3gsvIfSbySsURt_D6Tpw3GW4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Injection
- **影响产品**：GLPI
- **收录日期**：2024-02-22
- **PoC 状态**：Not yet public

## 描述

GLPI-Project GLPI存在命令注入漏洞。该漏洞是由于对发送到站点htmLawedTest.php的用户配置数据验证不当导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/glpi-project/glpi/security/advisories/GHSA-c5gx-789q-5pcr
- https://raw.githubusercontent.com/rapid7/metasploit-framework/master/modules/exploits/linux/http/glpi_htmlawed_php_injection.rb
- https://sploitus.com/exploit?id=MSF:EXPLOIT-LINUX-HTTP-GLPI_HTMLAWED_PHP_INJECTION-
- https://stack.chaitin.com/vuldb/detail/71e4d8de-28ec-41e2-a373-e2d773509978
- https://www.cert.ssi.gouv.fr/alerte/CERTFR-2022-ALE-010/
- https://packetstormsecurity.com/files/169501/GLPI-10.0.2-Command-Injection.html
- https://vulnerability.circl.lu/vuln/CVE-2022-35914
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:CTS:GLPI-HTMLLAWEDTEST-RCE.html
- https://github.com/Orange-Cyberdefense/CVE-repository/
- https://github.com/cosad3s/CVE-2022-35914-poc
