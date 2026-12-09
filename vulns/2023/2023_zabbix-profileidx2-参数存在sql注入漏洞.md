---
title: Zabbix profileIdx2 参数存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: zabbix
product: Zabbix
published: '2023-03-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/C--3Fxb3WZt3PTgXMrGWHgwCj9oWv3h73F0ummObLjBu-9fSUiQVmogTXBq5nGEbXokdL2ffr28bs0IevW8oIxFzvgmmzkfvRg
references:
- https://vulapps.evalbug.com/z_zabbix_1/
- https://www.cnblogs.com/s0ky1xd/p/5874043.html
- https://zhuanlan.zhihu.com/p/66248991
- https://xxh.ahtcm.edu.cn/info/1201/6141.htm
- https://zhuanlan.zhihu.com/p/22066760
- https://cloud.tencent.com/developer/article/1090969
- https://blog.nsfocus.net/sql-zabbix-analysis-protection-scheme-injection-vulnerability/
- https://www.secpulse.com/archives/51168.html
- https://www.cnblogs.com/Fluorescence-tjy/p/5858696.html
- https://seclists.org/fulldisclosure/2016/Aug/79
- https://seclists.org/fulldisclosure/2016/Aug/60
- https://www.lightless.me/archives/zabbix-sql-injection.html
- https://www.anquanke.com/post/id/84406
- https://github.com/Medicean/VulApps/wiki/%E6%BC%8F%E6%B4%9E%E7%8E%AF%E5%A2%83%E9%80%9F%E6%9F%A5%E5%88%97%E8%A1%A8
---

# Zabbix profileIdx2 参数存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/C--3Fxb3WZt3PTgXMrGWHgwCj9oWv3h73F0ummObLjBu-9fSUiQVmogTXBq5nGEbXokdL2ffr28bs0IevW8oIxFzvgmmzkfvRg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Zabbix
- **收录日期**：2023-03-24
- **PoC 状态**：Not yet public

## 描述

Zabbix 3.0.3版本存在SQL注入漏洞。攻击者利用漏洞可注入任意SQL命令，获取网站数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://vulapps.evalbug.com/z_zabbix_1/
- https://www.cnblogs.com/s0ky1xd/p/5874043.html
- https://zhuanlan.zhihu.com/p/66248991
- https://xxh.ahtcm.edu.cn/info/1201/6141.htm
- https://zhuanlan.zhihu.com/p/22066760
- https://cloud.tencent.com/developer/article/1090969
- https://blog.nsfocus.net/sql-zabbix-analysis-protection-scheme-injection-vulnerability/
- https://www.secpulse.com/archives/51168.html
- https://www.cnblogs.com/Fluorescence-tjy/p/5858696.html
- https://seclists.org/fulldisclosure/2016/Aug/79
- https://seclists.org/fulldisclosure/2016/Aug/60
- https://www.lightless.me/archives/zabbix-sql-injection.html
- https://www.anquanke.com/post/id/84406
- https://github.com/Medicean/VulApps/wiki/%E6%BC%8F%E6%B4%9E%E7%8E%AF%E5%A2%83%E9%80%9F%E6%9F%A5%E5%88%97%E8%A1%A8
