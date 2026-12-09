---
title: H3Chttp服务器 /web/login SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: H3C
published: '2025-02-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/r8CdBxbkWQDy2YZWsyWxdKs2JUSZl0nZUjYSw5WLGTf5Qk1ECi6k1jqlUTfIFmcJWMgNXMAkOqhV13Yv1Lj9XugSKG6qvA
references:
- https://www.ddpoc.com/DVB-2025-8764.html
- https://cn.t00ls.com/articles-73213.html
- https://www.secevery.com/toBugInfo?id=1871487202532048897
- https://trustcomputing.com.cn/bbs/viewthread.php?tid=509
- https://wy.zone.ci/bug_detail.php/wooyun_zone/bug_detail.php?wybug_id=wooyun-2016-0194091
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-43472
- https://www.h3c.com/cn/d_201701/972750_30003_0.htm
- https://www.ddpoc.com/DVB-2024-7916.html
- https://github.com/Threekiii/Awesome-POC
---

# H3Chttp服务器 /web/login SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/r8CdBxbkWQDy2YZWsyWxdKs2JUSZl0nZUjYSw5WLGTf5Qk1ECi6k1jqlUTfIFmcJWMgNXMAkOqhV13Yv1Lj9XugSKG6qvA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：H3C
- **收录日期**：2025-02-13
- **PoC 状态**：Not yet public

## 描述

H3Chttp服务器 在/web/login接口存在SQL注入漏洞，未经身份验证的恶意攻击者利用 SQL注入漏洞获取数据库中的信息（例如管理员后台密码、站点用户个人信息）之外，攻击者甚至可以在高权限下向服务器写入命令，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-8764.html
- https://cn.t00ls.com/articles-73213.html
- https://www.secevery.com/toBugInfo?id=1871487202532048897
- https://trustcomputing.com.cn/bbs/viewthread.php?tid=509
- https://wy.zone.ci/bug_detail.php/wooyun_zone/bug_detail.php?wybug_id=wooyun-2016-0194091
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-43472
- https://www.h3c.com/cn/d_201701/972750_30003_0.htm
- https://www.ddpoc.com/DVB-2024-7916.html
- https://github.com/Threekiii/Awesome-POC
