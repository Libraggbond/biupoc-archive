---
title: Apache Log4j2 远程代码执行漏洞利用尝试 - HTTP Header
cve: ''
severity: 高危
type: Code-execution
vendor: apache
product: Apache Log4j2
published: '2024-03-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ESBcXe9dFv5J-A4KphA6DlYmj1HtpoxsBMWJ-UIwQNL0Vj89cfUDQZ2BJqyWu5x42pAhgqhMoEjS_V4NxvkR6RB4c9vL6iupRL7yDZoxZiNZyPQr1xoVzE8H7w
references:
- https://blog.cloudflare.com/zh-cn/inside-the-log4j2-vulnerability-cve-2021-44228/
- https://www.anquanke.com/post/id/262668
- https://www.secrss.com/articles/37160
- https://nic.nwupl.edu.cn/wlaq/yjtz/89611.htm
- https://stack.chaitin.com/vuldb/detail/fcc63ba8-3aaa-4c64-bff5-98332c3d2f3f
- https://www.pa55w0rd.online/log4j/
- https://zhuanlan.zhihu.com/p/443689489
- https://www.green-computing.com/official2/cn/newsevents/news_is_20220103.html
- https://etnc.gduf.edu.cn/info/1034/1404.htm
- https://developer.aliyun.com/article/888688
- https://github.com/Goqi/ELong
- https://github.com/merlinepedra25/AttackWebFrameworkTools-5.0
- https://www.cnblogs.com/hzhsec/p/19418078
- https://www.cnblogs.com/doris5/articles/19918223
- https://www.cnblogs.com/M0urn/articles/17761205.html
---

# Apache Log4j2 远程代码执行漏洞利用尝试 - HTTP Header

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ESBcXe9dFv5J-A4KphA6DlYmj1HtpoxsBMWJ-UIwQNL0Vj89cfUDQZ2BJqyWu5x42pAhgqhMoEjS_V4NxvkR6RB4c9vL6iupRL7yDZoxZiNZyPQr1xoVzE8H7w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Code-execution
- **影响产品**：Apache Log4j2
- **收录日期**：2024-03-14
- **PoC 状态**：Not yet public

## 描述

Apache log4j2存在远程代码执行漏洞，此漏洞是缺乏校验导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.cloudflare.com/zh-cn/inside-the-log4j2-vulnerability-cve-2021-44228/
- https://www.anquanke.com/post/id/262668
- https://www.secrss.com/articles/37160
- https://nic.nwupl.edu.cn/wlaq/yjtz/89611.htm
- https://stack.chaitin.com/vuldb/detail/fcc63ba8-3aaa-4c64-bff5-98332c3d2f3f
- https://www.pa55w0rd.online/log4j/
- https://zhuanlan.zhihu.com/p/443689489
- https://www.green-computing.com/official2/cn/newsevents/news_is_20220103.html
- https://etnc.gduf.edu.cn/info/1034/1404.htm
- https://developer.aliyun.com/article/888688
- https://github.com/Goqi/ELong
- https://github.com/merlinepedra25/AttackWebFrameworkTools-5.0
- https://www.cnblogs.com/hzhsec/p/19418078
- https://www.cnblogs.com/doris5/articles/19918223
- https://www.cnblogs.com/M0urn/articles/17761205.html
