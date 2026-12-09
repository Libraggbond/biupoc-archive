---
title: Network Technologies Inc ENVIROMUX存在默认口令
cve: ''
severity: 高危
type: 弱口令
vendor: ''
product: Network Technologies Inc ENVIROMUX
published: '2025-08-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-x3WO-0vOR-K6fIpJXU3bYxy433w4lxzrrGcjWoSqy8rl30Cip1XNlS1RmbP9I-Yh0dWjQ3bYcI6LQDBsWW_eVYOb2nWdLIav6PuHwH6Ug
references:
- https://www.networktechinc.com/pdf/enviromux-using-ldap.pdf
- https://www.networktechinc.com/appnotes/enviro-sems-pswd.html
- https://github.com/projectdiscovery/nuclei-templates/issues/12028
- https://www.networktechinc.com/pdf/enviromux-xd-restore-defaults-via-rs232.pdf
- http://files.server-rack-online.com/nti/man253-qs.pdf
- https://www.networktechinc.com/pdf/man154-scm.pdf
- https://ddpoc.com/DVB-2025-10065.html
- https://pentest-tools.com/vulnerabilities-exploits/network-technologies-inc-enviromux-default-login_27103
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/default-logins/nti/enviromuux-default-login.yaml
- https://www.networktechinc.com/pdf/man155.pdf
---

# Network Technologies Inc ENVIROMUX存在默认口令

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-x3WO-0vOR-K6fIpJXU3bYxy433w4lxzrrGcjWoSqy8rl30Cip1XNlS1RmbP9I-Yh0dWjQ3bYcI6LQDBsWW_eVYOb2nWdLIav6PuHwH6Ug) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：弱口令
- **影响产品**：Network Technologies Inc ENVIROMUX
- **收录日期**：2025-08-28
- **PoC 状态**：Not yet public

## 描述

Network Technologies IncENVIROMUX存在默认口令，攻击者通过接口登录获得sessionId后，将sessionId设置到浏览器cookie中，刷新首页可以直接登录成功。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.networktechinc.com/pdf/enviromux-using-ldap.pdf
- https://www.networktechinc.com/appnotes/enviro-sems-pswd.html
- https://github.com/projectdiscovery/nuclei-templates/issues/12028
- https://www.networktechinc.com/pdf/enviromux-xd-restore-defaults-via-rs232.pdf
- http://files.server-rack-online.com/nti/man253-qs.pdf
- https://www.networktechinc.com/pdf/man154-scm.pdf
- https://ddpoc.com/DVB-2025-10065.html
- https://pentest-tools.com/vulnerabilities-exploits/network-technologies-inc-enviromux-default-login_27103
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/default-logins/nti/enviromuux-default-login.yaml
- https://www.networktechinc.com/pdf/man155.pdf
