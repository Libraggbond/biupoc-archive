---
title: vBulletin SQL注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: vbulletin
product: vBulletin
published: '2019-10-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/frON-c6WbW-C0siUGHkGiKFBpRekZrW69sS4x4fUuqjmAqi-NKSjj9De-lvtFFGh8ZI
references:
- https://avd.aliyun.com/product?prod=vbulletin
- https://avd.aliyun.com/detail?id=AVD-2019-17271
- https://avd.aliyun.com/detail?id=AVD-2020-12720
- https://wlzx.cug.edu.cn/info/1072/1984.htm
- https://qkl.seebug.org/vuldb/ssvid-92354
- https://nosec.org/m/share/3022.html
- https://www.tenablecloud.cn/plugins/nessus/136613
- https://www.ddpoc.com/DVB-2021-2220.html
- https://www.dptech.com/index.php?m=content&c=index&a=show&catid=75&id=1312
- https://forum.90sec.com/t/topic/1024
- https://nvd.nist.gov/vuln/detail/CVE-2016-6195
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:SQL:INJ:VBULLETIN-NODEID.html
- https://www.invicti.com/web-application-vulnerabilities/vbulletin-5-6-1-nodeid-sql-injection
- https://exchange.xforce.ibmcloud.com/vulnerabilities/29174
- https://github.com/advisories/GHSA-fmfq-vq8h-c3vf
- https://advisories.checkpoint.com/defense/advisories/public/2014/cpai-2014-1541.html
- https://www.tenable.com/blog/cve-2020-12720-vbulletin-urges-users-to-patch-undisclosed-security-vulnerability
- https://blog.sucuri.net/2014/07/sql-injection-on-vbulletin-5-x.html
---

# vBulletin SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/frON-c6WbW-C0siUGHkGiKFBpRekZrW69sS4x4fUuqjmAqi-NKSjj9De-lvtFFGh8ZI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：vBulletin
- **收录日期**：2019-10-08
- **PoC 状态**：Not yet public

## 描述

vBulletin是美国InternetBrands和vBulletinSolutions公司的一款基于PHP和MySQL的开源Web论坛程序。 vBulletin 5.5.4版本中存在SQL注入漏洞。该漏洞源于基于数据库的应用缺少对外部输入SQL语句的验证。攻击者可利用该漏洞执行非法SQL命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/product?prod=vbulletin
- https://avd.aliyun.com/detail?id=AVD-2019-17271
- https://avd.aliyun.com/detail?id=AVD-2020-12720
- https://wlzx.cug.edu.cn/info/1072/1984.htm
- https://qkl.seebug.org/vuldb/ssvid-92354
- https://nosec.org/m/share/3022.html
- https://www.tenablecloud.cn/plugins/nessus/136613
- https://www.ddpoc.com/DVB-2021-2220.html
- https://www.dptech.com/index.php?m=content&c=index&a=show&catid=75&id=1312
- https://forum.90sec.com/t/topic/1024
- https://nvd.nist.gov/vuln/detail/CVE-2016-6195
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:SQL:INJ:VBULLETIN-NODEID.html
- https://www.invicti.com/web-application-vulnerabilities/vbulletin-5-6-1-nodeid-sql-injection
- https://exchange.xforce.ibmcloud.com/vulnerabilities/29174
- https://github.com/advisories/GHSA-fmfq-vq8h-c3vf
- https://advisories.checkpoint.com/defense/advisories/public/2014/cpai-2014-1541.html
- https://www.tenable.com/blog/cve-2020-12720-vbulletin-urges-users-to-patch-undisclosed-security-vulnerability
- https://blog.sucuri.net/2014/07/sql-injection-on-vbulletin-5-x.html
