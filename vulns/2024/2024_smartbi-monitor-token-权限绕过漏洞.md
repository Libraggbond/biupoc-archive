---
title: Smartbi monitor token 权限绕过漏洞
cve: ''
severity: 中危
type: Info-Disclosure
vendor: smartbi
product: Smartbi
published: '2024-08-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uTCc0FYlpvV4lYULOjp--nGqCNrzOsM7B3EhvqXl_hJOqcyrhIn8O-SEZUHDpTmwFF4RL0c8wTSlX5OPsPyJfn50mQ
references:
- https://ho1l0w-by.github.io/2023/09/21/Smartbi%E7%B3%BB%E5%88%97%E6%BC%8F%E6%B4%9E%E8%AF%A6%E8%A7%A3%EF%BC%9A/
- https://github.com/ax1sX/SecurityList/blob/main/Java_OA/Smartbi_Audit.md
- https://stack.chaitin.com/techblog/detail/142
- https://www.cnblogs.com/hetianlab/p/17672337.html
- https://x.threatbook.com/v5/article?threatInfoID=52904
- https://www.secrss.com/articles/58121?app=1
- https://www.secrss.com/articles/57634
- https://0xf4n9x.github.io/smartbi-monitorservice-token-disclosure.html
- https://www.snakin.top/posts/smartbi%E6%9D%83%E9%99%90%E7%BB%95%E8%BF%87%E6%BC%8F%E6%B4%9Ev11/
- https://www.h3c.com/cn/d_202309/1930997_30003_0.htm
- https://blog.csdn.net/YJ_12340/article/details/131943039
- https://zhuanlan.zhihu.com/p/651900003
- https://zhuanlan.zhihu.com/p/651907254
- https://juejin.cn/post/7267090979525509176
- https://stack.chaitin.com/vuldb/detail/a610bea1-cde7-4c5a-97e7-cf885280458f
---

# Smartbi monitor token 权限绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uTCc0FYlpvV4lYULOjp--nGqCNrzOsM7B3EhvqXl_hJOqcyrhIn8O-SEZUHDpTmwFF4RL0c8wTSlX5OPsPyJfn50mQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Info-Disclosure
- **影响产品**：Smartbi
- **收录日期**：2024-08-08
- **PoC 状态**：Not yet public

## 描述

Smartbi存在权限绕过漏洞，该漏洞是由于 monitor/token 接口对用户的权限校验不当导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ho1l0w-by.github.io/2023/09/21/Smartbi%E7%B3%BB%E5%88%97%E6%BC%8F%E6%B4%9E%E8%AF%A6%E8%A7%A3%EF%BC%9A/
- https://github.com/ax1sX/SecurityList/blob/main/Java_OA/Smartbi_Audit.md
- https://stack.chaitin.com/techblog/detail/142
- https://www.cnblogs.com/hetianlab/p/17672337.html
- https://x.threatbook.com/v5/article?threatInfoID=52904
- https://www.secrss.com/articles/58121?app=1
- https://www.secrss.com/articles/57634
- https://0xf4n9x.github.io/smartbi-monitorservice-token-disclosure.html
- https://www.snakin.top/posts/smartbi%E6%9D%83%E9%99%90%E7%BB%95%E8%BF%87%E6%BC%8F%E6%B4%9Ev11/
- https://www.h3c.com/cn/d_202309/1930997_30003_0.htm
- https://blog.csdn.net/YJ_12340/article/details/131943039
- https://zhuanlan.zhihu.com/p/651900003
- https://zhuanlan.zhihu.com/p/651907254
- https://juejin.cn/post/7267090979525509176
- https://stack.chaitin.com/vuldb/detail/a610bea1-cde7-4c5a-97e7-cf885280458f
