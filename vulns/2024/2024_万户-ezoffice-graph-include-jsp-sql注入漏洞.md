---
title: 万户 ezOFFICE graph_include.jsp SQL注入漏洞
cve: ''
severity: 高危
type: Injection
vendor: 万户
product: ezOFFICE
published: '2024-08-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/EkYVFqG53xEcTiNIp7r0_oLQvjVOTtDJ5IgMiRl6rbQdeK--ypK8zfo5WIRP4Yd2hQnagsNzc6Iwk3SbYi-WH6H6L15UxjLXwCY
references:
- https://github.com/zan8in/wy876-POC/blob/main/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7ezOFFICE%E7%B3%BB%E7%BB%9Fgraph_include.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1821791942430859265
- https://cn-sec.com/archives/3055005.html
- https://blog.csdn.net/fushuang333/article/details/137557320
- https://zhuanlan.zhihu.com/p/1932214870562047555
---

# 万户 ezOFFICE graph_include.jsp SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/EkYVFqG53xEcTiNIp7r0_oLQvjVOTtDJ5IgMiRl6rbQdeK--ypK8zfo5WIRP4Yd2hQnagsNzc6Iwk3SbYi-WH6H6L15UxjLXwCY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Injection
- **影响产品**：ezOFFICE
- **收录日期**：2024-08-09
- **PoC 状态**：Not yet public

## 描述

万户 ezOFFICE存在SQL注入漏洞。此漏洞是由于graph_include.jsp对用户发送的请求缺乏校验导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/zan8in/wy876-POC/blob/main/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7ezOFFICE%E7%B3%BB%E7%BB%9Fgraph_include.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1821791942430859265
- https://cn-sec.com/archives/3055005.html
- https://blog.csdn.net/fushuang333/article/details/137557320
- https://zhuanlan.zhihu.com/p/1932214870562047555
