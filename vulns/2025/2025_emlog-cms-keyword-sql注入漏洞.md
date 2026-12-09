---
title: Emlog CMS keyword SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: Emlog
published: '2025-04-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/0_nD706W3hQh9_fQPPiBZZMvlGkTs8mOKiSzZipEb-n47Qvee1e2p1SivW9M0yGwuYmQ-oy2rOT_Xw
references:
- https://www.secevery.com/toBugInfo?id=1909184229562695681
- https://www.cnblogs.com/xiaoyunxiaogang/p/18844823
- https://cn-sec.com/archives/3911948.html
- https://emlog.vip/thread-2131-1-1.html
- https://www.4awl.net/14105.html
- https://github.com/emlog/emlog/security/advisories/GHSA-w6xc-r6x5-m77c
- https://avd.aliyun.com/detail?id=AVD-2025-30372
- https://cn-sec.com/archives/4006454.html
---

# Emlog CMS keyword SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0_nD706W3hQh9_fQPPiBZZMvlGkTs8mOKiSzZipEb-n47Qvee1e2p1SivW9M0yGwuYmQ-oy2rOT_Xw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Emlog
- **收录日期**：2025-04-07
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1909184229562695681
- https://www.cnblogs.com/xiaoyunxiaogang/p/18844823
- https://cn-sec.com/archives/3911948.html
- https://emlog.vip/thread-2131-1-1.html
- https://www.4awl.net/14105.html
- https://github.com/emlog/emlog/security/advisories/GHSA-w6xc-r6x5-m77c
- https://avd.aliyun.com/detail?id=AVD-2025-30372
- https://cn-sec.com/archives/4006454.html
