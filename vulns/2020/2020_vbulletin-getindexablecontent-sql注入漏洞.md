---
title: vBulletin getIndexableContent SQL注入漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: vbulletin
product: vBulletin
published: '2020-05-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gfTlG4kbtQy-SaICFGOmfd2jvP3wMt6fZ11SzLuXyKoNinr-nzHjPzHQvgQsoCZObYk7CsOxuuJ0C9pN7bHoZb382ylTGQ
references:
- https://www.tenable.com/plugins/nessus/136613
- https://www.invicti.com/web-application-vulnerabilities/vbulletin-5-6-1-nodeid-sql-injection
- https://vulners.com/packetstorm/PACKETSTORM:180699
- https://www.rapid7.com/db/modules/exploit/multi/http/vbulletin_getindexablecontent/
- https://github.com/rapid7/metasploit-framework/blob/master/documentation/modules/auxiliary/gather/vbulletin_getindexablecontent_sqli.md
- https://www.tenablecloud.cn/plugins/nessus/136613
- https://avd.aliyun.com/detail?id=AVD-2020-12720
- https://www.acunetix.com/vulnerabilities/web/vbulletin-5-6-1-nodeid-sql-injection/
- https://wlzx.cug.edu.cn/info/1072/1984.htm
- https://forum.90sec.com/t/topic/1024
- https://sploitus.com/exploit?id=PACKETSTORM:189564
- https://avd.aliyun.com/product?prod=vbulletin
---

# vBulletin getIndexableContent SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gfTlG4kbtQy-SaICFGOmfd2jvP3wMt6fZ11SzLuXyKoNinr-nzHjPzHQvgQsoCZObYk7CsOxuuJ0C9pN7bHoZb382ylTGQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：vBulletin
- **收录日期**：2020-05-08
- **PoC 状态**：Not yet public

## 描述

5.5.6pl1之前的vBulletin，5.6.0pl1之前的5.6.0和5.6.1pl1之前的5.6.1具有错误的访问控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.tenable.com/plugins/nessus/136613
- https://www.invicti.com/web-application-vulnerabilities/vbulletin-5-6-1-nodeid-sql-injection
- https://vulners.com/packetstorm/PACKETSTORM:180699
- https://www.rapid7.com/db/modules/exploit/multi/http/vbulletin_getindexablecontent/
- https://github.com/rapid7/metasploit-framework/blob/master/documentation/modules/auxiliary/gather/vbulletin_getindexablecontent_sqli.md
- https://www.tenablecloud.cn/plugins/nessus/136613
- https://avd.aliyun.com/detail?id=AVD-2020-12720
- https://www.acunetix.com/vulnerabilities/web/vbulletin-5-6-1-nodeid-sql-injection/
- https://wlzx.cug.edu.cn/info/1072/1984.htm
- https://forum.90sec.com/t/topic/1024
- https://sploitus.com/exploit?id=PACKETSTORM:189564
- https://avd.aliyun.com/product?prod=vbulletin
