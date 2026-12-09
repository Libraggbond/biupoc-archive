---
title: 用友U8-Cloud ActionServlet SQL注入漏洞
cve: ''
severity: 中危
type: Injection
vendor: 用友
product: 用友U8 Cloud
published: '2024-07-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/l0VCrOuIgl3Y_TubNfRmHAQeuvsAlM8haOUwUDxWhSzY8pYFJa-ffYil95lh2kPBipGOig-Ln7sfbUJW2CY2PGs2joQT
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3MultiRepChooseAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/weixin_45790890/article/details/141966895
- https://xxhglzx.ayit.edu.cn/info/1019/1269.htm
- https://starmap.dbappsecurity.com.cn/info/7219
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3approveservlet%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.mhtsec.com/309/
- https://xxhc.shengda.edu.cn/info/1032/1168.htm
- https://comate.baidu.com/zh/page/vj2gzmux9gm
- https://juejin.cn/post/7317844669228302371
- https://www.gitlink.org.cn/dnrops/wy876_POC
- https://mrxn.net/jswz/yonyou-u8cloud-QuerySoapServlet-sqli.html
- https://cn-sec.com/archives/3137823.html
- https://blog.csdn.net/xc_214/article/details/142002038
---

# 用友U8-Cloud ActionServlet SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/l0VCrOuIgl3Y_TubNfRmHAQeuvsAlM8haOUwUDxWhSzY8pYFJa-ffYil95lh2kPBipGOig-Ln7sfbUJW2CY2PGs2joQT) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Injection
- **影响产品**：用友U8 Cloud
- **收录日期**：2024-07-26
- **PoC 状态**：Not yet public

## 描述

用友U8-Cloud中存在SQL注入漏洞，此漏洞是由于ActionServlet未充分验证用户输入的数据所导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3MultiRepChooseAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/weixin_45790890/article/details/141966895
- https://xxhglzx.ayit.edu.cn/info/1019/1269.htm
- https://starmap.dbappsecurity.com.cn/info/7219
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3approveservlet%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.mhtsec.com/309/
- https://xxhc.shengda.edu.cn/info/1032/1168.htm
- https://comate.baidu.com/zh/page/vj2gzmux9gm
- https://juejin.cn/post/7317844669228302371
- https://www.gitlink.org.cn/dnrops/wy876_POC
- https://mrxn.net/jswz/yonyou-u8cloud-QuerySoapServlet-sqli.html
- https://cn-sec.com/archives/3137823.html
- https://blog.csdn.net/xc_214/article/details/142002038
