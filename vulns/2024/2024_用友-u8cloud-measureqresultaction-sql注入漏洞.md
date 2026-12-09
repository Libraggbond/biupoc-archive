---
title: 用友 U8Cloud MeasureQResultAction SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友U8+
published: '2024-08-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/UUQFY6ly1SgW3puKIDHZGPrSFoUR9A6Zh3J84Yn1HP4eTVc57vKKCa-ED4Q2xJgmnZCZ9pNRVHx8_EvQCT7xDcHnGuMYypwiz-1FLw
references:
- https://github.com/zan8in/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3MeasureQResultAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-8066.html
- https://www.secevery.com/toBugInfo?id=1827952536942977026
- https://cn-sec.com/archives/3097192.html
- https://cn-sec.com/archives/3139836.html
- https://cn-sec.com/archives/tag/measureqresultaction
---

# 用友 U8Cloud MeasureQResultAction SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UUQFY6ly1SgW3puKIDHZGPrSFoUR9A6Zh3J84Yn1HP4eTVc57vKKCa-ED4Q2xJgmnZCZ9pNRVHx8_EvQCT7xDcHnGuMYypwiz-1FLw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友U8+
- **收录日期**：2024-08-26
- **PoC 状态**：Not yet public

## 描述

用友U8Cloud存在SQL注入漏洞。该漏洞出现在 /service/~iufo/com.ufida.web.action.ActionServlet 路径下的 selectQueryCondition 参数中，攻击者可以通过在注入恶意SQL代码来操纵数据库。在成功利用此漏洞后，攻击者不仅可以读取、修改或删除数据库中的敏感数据，还可能进一步获取数据库服务器的系统权限，执行系统命令，从而对整个系统造成更广泛的破坏和控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/zan8in/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3MeasureQResultAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-8066.html
- https://www.secevery.com/toBugInfo?id=1827952536942977026
- https://cn-sec.com/archives/3097192.html
- https://cn-sec.com/archives/3139836.html
- https://cn-sec.com/archives/tag/measureqresultaction
