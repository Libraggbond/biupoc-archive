---
title: CRMEB /api/products selectId参数 SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: crmeb
product: CRMEB
published: '2024-06-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-7uWmFZCmMTnajcx3WDKb1R05N_1TwjkZhzeWJ5YiWGmM8Bc9QgjMN-169zdLHsNchREv6naCMXPFFOT7PuGLju5-5SQ-xz1Gfbw
references:
- https://www.crmeb.com/ask/thread/46298
- https://www.secevery.com/toAticleInfo?id=9e7f820f29404a5358ea75ea7e1ce4f8
- https://blog.csdn.net/weixin_52673410/article/details/143114263
- https://cn-sec.com/archives/2863292.html
- https://github.com/H1d3r/vulnpocs/blob/main/CRMEB/CRMEB%E5%BC%80%E6%BA%90%E5%95%86%E5%9F%8Ev5.2.2%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.crmeb.com/ask/thread/49327
- https://blog.csdn.net/study/article/details/150546101
- https://cn-sec.com/archives/2869102.html
- https://github.com/chaitin/xray/pull/1843
- https://www.crmeb.com/ask/thread/46823
---

# CRMEB /api/products selectId参数 SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-7uWmFZCmMTnajcx3WDKb1R05N_1TwjkZhzeWJ5YiWGmM8Bc9QgjMN-169zdLHsNchREv6naCMXPFFOT7PuGLju5-5SQ-xz1Gfbw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：CRMEB
- **收录日期**：2024-06-14
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.crmeb.com/ask/thread/46298
- https://www.secevery.com/toAticleInfo?id=9e7f820f29404a5358ea75ea7e1ce4f8
- https://blog.csdn.net/weixin_52673410/article/details/143114263
- https://cn-sec.com/archives/2863292.html
- https://github.com/H1d3r/vulnpocs/blob/main/CRMEB/CRMEB%E5%BC%80%E6%BA%90%E5%95%86%E5%9F%8Ev5.2.2%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.crmeb.com/ask/thread/49327
- https://blog.csdn.net/study/article/details/150546101
- https://cn-sec.com/archives/2869102.html
- https://github.com/chaitin/xray/pull/1843
- https://www.crmeb.com/ask/thread/46823
