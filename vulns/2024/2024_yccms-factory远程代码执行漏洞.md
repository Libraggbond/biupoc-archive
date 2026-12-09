---
title: YCCMS Factory远程代码执行漏洞
cve: ''
severity: 高危
type: Code-execution
vendor: ''
product: YCCMS Factory
published: '2024-05-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3iyx0wLN28IchUkB3mwbirvfYmpwXRaOvbRZSonF_JW0_b_irzPb8gXzf5gAcJP1hxslIKghjNjMTh2dG2vztw
references:
- https://zhuanlan.zhihu.com/p/717641991
- https://www.cnblogs.com/anquankeyinyang/articles/15519326.html
- https://www.cnblogs.com/qianxiao996/p/13574601.html
- https://txluck.github.io/2021/10/26/yccms%E5%AE%A1%E8%AE%A1/
- https://www.cnblogs.com/chuanchu/p/19042847
- https://cn-sec.com/archives/1720673.html
- https://cn-sec.com/archives/710076.html
- https://www.techug.com/post/php-file_exists-problem/
---

# YCCMS Factory远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3iyx0wLN28IchUkB3mwbirvfYmpwXRaOvbRZSonF_JW0_b_irzPb8gXzf5gAcJP1hxslIKghjNjMTh2dG2vztw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Code-execution
- **影响产品**：YCCMS Factory
- **收录日期**：2024-05-17
- **PoC 状态**：Not yet public

## 描述

YCCMS 存在远程代码执行漏洞。该漏洞是由于应用对用户请求中参数a的值验证不当导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zhuanlan.zhihu.com/p/717641991
- https://www.cnblogs.com/anquankeyinyang/articles/15519326.html
- https://www.cnblogs.com/qianxiao996/p/13574601.html
- https://txluck.github.io/2021/10/26/yccms%E5%AE%A1%E8%AE%A1/
- https://www.cnblogs.com/chuanchu/p/19042847
- https://cn-sec.com/archives/1720673.html
- https://cn-sec.com/archives/710076.html
- https://www.techug.com/post/php-file_exists-problem/
