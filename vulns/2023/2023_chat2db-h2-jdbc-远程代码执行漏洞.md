---
title: Chat2DB H2 JDBC 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: Chat2DB
published: '2023-08-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/QMG8C0-qq5PVvRMFTqGefp_t8cbGv5g_lU8JkCJxAOpGiEhBhCDdkZHtk2ds1_RPQpSyMaxr5fbfLsQVk1cW2bdDeA
references:
- https://github.com/chat2db/Chat2DB/issues/370
- https://avd.aliyun.com/detail?id=AVD-2023-1678173
- https://www.leavesongs.com/PENETRATION/talk-about-h2database-rce.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/database/H2-Database-Web-Console-%E6%9C%AA%E6%8E%88%E6%9D%83-JDBC-%E6%94%BB%E5%87%BB%E5%AF%BC%E8%87%B4%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-CVE-2022-23221.md
- https://rivers.chaitin.cn/blog/cq9k4ch0lnechd245jbg
- https://www.cnblogs.com/cwkiller/p/18957721
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/database/H2-Database-Web-Console-%E8%AE%A4%E8%AF%81%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CVE-2018-10054.md
---

# Chat2DB H2 JDBC 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QMG8C0-qq5PVvRMFTqGefp_t8cbGv5g_lU8JkCJxAOpGiEhBhCDdkZHtk2ds1_RPQpSyMaxr5fbfLsQVk1cW2bdDeA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Chat2DB
- **收录日期**：2023-08-01
- **PoC 状态**：Not yet public

## 描述

Chat2DB H2数据库的最新驱动存在安全漏洞，如果连接字符串可控，攻击者可以利用该漏洞执行任意命令获取服务器权限

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/chat2db/Chat2DB/issues/370
- https://avd.aliyun.com/detail?id=AVD-2023-1678173
- https://www.leavesongs.com/PENETRATION/talk-about-h2database-rce.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/database/H2-Database-Web-Console-%E6%9C%AA%E6%8E%88%E6%9D%83-JDBC-%E6%94%BB%E5%87%BB%E5%AF%BC%E8%87%B4%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-CVE-2022-23221.md
- https://rivers.chaitin.cn/blog/cq9k4ch0lnechd245jbg
- https://www.cnblogs.com/cwkiller/p/18957721
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/database/H2-Database-Web-Console-%E8%AE%A4%E8%AF%81%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CVE-2018-10054.md
