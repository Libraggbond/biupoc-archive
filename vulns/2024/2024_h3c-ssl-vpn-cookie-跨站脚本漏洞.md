---
title: H3C SSL VPN cookie 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: ''
product: ssl
published: '2024-02-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/KuVkM-lB06dXVDGG6l8dbUlGMbFW_8pjgfc6ghUnIiQJvMS5VH6JesAyixrPmh3hkrwOh4zHeFJ-BlzN95CBEw
references:
- https://www.nsfocus.net/vulndb/69253
- https://vulners.com/cnnvd/CNNVD-202207-690
- https://avd.aliyun.com/detail?id=AVD-2022-35416
- https://nvd.nist.gov/vuln/detail/CVE-2022-35416
- https://pentest-tools.com/vulnerabilities-exploits/h3c-ssl-vpn-2022-07-10-cross-site-scripting_2598
- https://github.com/advisories/GHSA-9x76-78gc-r3m9
- https://access.redhat.com/security/cve/cve-2022-35416
- https://stack.chaitin.com/poc/detail/686
- https://www.sxxdckj.com/cms/a/H3C-SSL-VPN-kua-zhan-jue-ben-lou-dong.html
- https://scanrepeat.com/vulnerability-database/ssl-vpn-cross-site-scripting
- https://www.variotdbs.pl/vuln/VAR-202207-0427/
---

# H3C SSL VPN cookie 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KuVkM-lB06dXVDGG6l8dbUlGMbFW_8pjgfc6ghUnIiQJvMS5VH6JesAyixrPmh3hkrwOh4zHeFJ-BlzN95CBEw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：ssl
- **收录日期**：2024-02-22
- **PoC 状态**：Not yet public

## 描述

H3C SSL VPN存在跨站脚本漏洞，此漏洞是由于对cookie验证不足导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.nsfocus.net/vulndb/69253
- https://vulners.com/cnnvd/CNNVD-202207-690
- https://avd.aliyun.com/detail?id=AVD-2022-35416
- https://nvd.nist.gov/vuln/detail/CVE-2022-35416
- https://pentest-tools.com/vulnerabilities-exploits/h3c-ssl-vpn-2022-07-10-cross-site-scripting_2598
- https://github.com/advisories/GHSA-9x76-78gc-r3m9
- https://access.redhat.com/security/cve/cve-2022-35416
- https://stack.chaitin.com/poc/detail/686
- https://www.sxxdckj.com/cms/a/H3C-SSL-VPN-kua-zhan-jue-ben-lou-dong.html
- https://scanrepeat.com/vulnerability-database/ssl-vpn-cross-site-scripting
- https://www.variotdbs.pl/vuln/VAR-202207-0427/
