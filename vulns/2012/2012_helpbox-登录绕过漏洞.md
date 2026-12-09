---
title: HelpBox 登录绕过漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: HelpBox
published: '2012-12-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Qs166SUXkXNqxKk9U0Kl_OSnFGvl9vRJxzKrgNMRhM0AWCwmkVigbot49-sgPuUdbo7vTuE
references:
- https://nvd.nist.gov/vuln/detail/CVE-2012-4974
- https://seclists.org/fulldisclosure/2012/Oct/186
- http://www.reactionpenetrationtesting.co.uk/helpbox-login-bypass.html
- https://exchange.xforce.ibmcloud.com/vulnerabilities/79644
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:LAYTON-HELPBOX-AUTH-BYPASS.html
- https://securityhome.eu/os//exploit.php?eid=1075538689508aec3122f891.03219668
- http://202.112.51.190:8080/vuln/VHN-58256
- https://zone.ci/aliyun/ali_nvd/204977.html
---

# HelpBox 登录绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Qs166SUXkXNqxKk9U0Kl_OSnFGvl9vRJxzKrgNMRhM0AWCwmkVigbot49-sgPuUdbo7vTuE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：HelpBox
- **收录日期**：2012-12-12
- **PoC 状态**：Not yet public

## 描述

Layton Helpbox是一套基于Web的桌面帮助系统。 HelpBox中存在登录绕过漏洞，该漏洞源于如下cookies控制用户登录会话，修改后可以用管理员或其他用户登录。攻击者利用该漏洞将‘loggedinuserusergroup’设置为‘administrator’可获得全部权限： loggedinenduser，loggedinendusername，loggedinuserusergroup (administrator)，loggedinuser，loggedinusername。Helpbox 4.4.0版本中存在漏洞，其他版本也可能受到影响。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2012-4974
- https://seclists.org/fulldisclosure/2012/Oct/186
- http://www.reactionpenetrationtesting.co.uk/helpbox-login-bypass.html
- https://exchange.xforce.ibmcloud.com/vulnerabilities/79644
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:LAYTON-HELPBOX-AUTH-BYPASS.html
- https://securityhome.eu/os//exploit.php?eid=1075538689508aec3122f891.03219668
- http://202.112.51.190:8080/vuln/VHN-58256
- https://zone.ci/aliyun/ali_nvd/204977.html
