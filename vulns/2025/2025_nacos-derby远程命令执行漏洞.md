---
title: Nacos Derby远程命令执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: nacos
product: Nacos Derby
published: '2025-07-22 17:18:23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XFFaLLWNj8lpYUBx3QdYl_zGsYvF9GJCf9OvL0kET3jRpx2hQEFhkiVPQPeiEHyJXNguVhuaQtvV9oW4fr8
references:
- https://github.com/adysec/POC/blob/main/wpoc/Nacos/Nacos%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://comate.baidu.com/zh/page/085r4vemaj7
- https://rivers.chaitin.cn/blog/cqdnvhh0lnee0vjd5cvg
- https://www.secrss.com/articles/68276
- https://wlaq.dlut.edu.cn/info/1095/5094.htm
- https://cloud.tencent.com/developer/article/2470017
- https://nacos.io/blog/faq/nacos-user-question-history16278/
- https://www.antiy.net/p/nacos-remote-code-execution-vulnerability-risk-advisory/
- https://github.com/Wileysec/nacos_derby_rce
- https://zhuanlan.zhihu.com/p/719081738
---

# Nacos Derby远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XFFaLLWNj8lpYUBx3QdYl_zGsYvF9GJCf9OvL0kET3jRpx2hQEFhkiVPQPeiEHyJXNguVhuaQtvV9oW4fr8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Nacos Derby
- **收录日期**：2025-07-22 17:18:23
- **PoC 状态**：Not yet public

## 描述

命令执行漏洞是指攻击者通过构造特定的请求，使得服务器端执行非预期的命令，从而可能导致未授权的数据访问、权限提升、服务中断等严重后果。这种漏洞通常由于应用程序对用户输入的验证不充分或者对外部命令调用缺乏必要的安全控制而产生。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/Nacos/Nacos%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://comate.baidu.com/zh/page/085r4vemaj7
- https://rivers.chaitin.cn/blog/cqdnvhh0lnee0vjd5cvg
- https://www.secrss.com/articles/68276
- https://wlaq.dlut.edu.cn/info/1095/5094.htm
- https://cloud.tencent.com/developer/article/2470017
- https://nacos.io/blog/faq/nacos-user-question-history16278/
- https://www.antiy.net/p/nacos-remote-code-execution-vulnerability-risk-advisory/
- https://github.com/Wileysec/nacos_derby_rce
- https://zhuanlan.zhihu.com/p/719081738
