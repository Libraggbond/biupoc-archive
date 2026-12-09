---
title: 任我行CRM WeiXinApp_Message XXE漏洞
cve: ''
severity: 中危
type: XXE
vendor: ''
product: 任我行CRM
published: '2024-12-16 18:29:46'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/dM2I0zjr6FL0_kCxuUCvb_GFLZvgsPkxV40nuEzGWG9nf8WbrOYzGsdvC-GAgFz6HxrOgsWmYM2ZzIrNjMFzAgQ
references:
- https://github.com/Nriver/wy876-POC
- https://github.com/hack007x/veil_poc
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.gm7.org/archives/32778
- https://cn-sec.com/archives/2357829.html
- https://blog.csdn.net/weixin_48539059/category_12273034.html
- https://mrxn.net/tag/%E7%94%A8%E5%8F%8B
---

# 任我行CRM WeiXinApp_Message XXE漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dM2I0zjr6FL0_kCxuUCvb_GFLZvgsPkxV40nuEzGWG9nf8WbrOYzGsdvC-GAgFz6HxrOgsWmYM2ZzIrNjMFzAgQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XXE
- **影响产品**：任我行CRM
- **收录日期**：2024-12-16 18:29:46
- **PoC 状态**：Not yet public

## 描述

XXE漏洞，即XML外部实体注入漏洞，是由于应用程序处理XML输入时，未正确配置或过滤外部实体引用导致的安全漏洞。攻击者可以通过构造恶意XML数据，导致服务器端信息泄露、拒绝服务攻击、远程代码执行等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Nriver/wy876-POC
- https://github.com/hack007x/veil_poc
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.gm7.org/archives/32778
- https://cn-sec.com/archives/2357829.html
- https://blog.csdn.net/weixin_48539059/category_12273034.html
- https://mrxn.net/tag/%E7%94%A8%E5%8F%8B
