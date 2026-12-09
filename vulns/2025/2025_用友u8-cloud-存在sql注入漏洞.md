---
title: 用友u8 cloud 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: u8 cloud
published: '2025-07-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/FLm6-ZNo4Tn8K_W3D-b9geH9TQVXyDTf13IgkYa2OAXdUrAoP5CIpcjHZ6coDcnn_6_N1dt-vczyYv4OFuva
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3uapbd.refdef.query%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/weixin_45790890/article/details/141966895
- https://mrxn.net/jswz/yonyou-u8cloud-MARosterPhotoServlet-sqli.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3approveservlet%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.mhtsec.com/309/
- https://xxhglzx.ayit.edu.cn/info/1019/1269.htm
- https://starmap.dbappsecurity.com.cn/info/7219
- https://comate.baidu.com/zh/page/vj2gzmux9gm
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3MultiRepChooseAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2724440.html
- https://www.cnblogs.com/0day-li/p/19007070
- https://juejin.cn/post/7317844669228302371
- https://www.ihonker.com/thread-32826-1-1.html
- https://mrxn.net/jswz/yonyou-u8cloud-QuerySoapServlet-sqli.html
- https://blog.csdn.net/qq_36618918/article/details/137913919
- https://cn-sec.com/archives/3137823.html
- https://github.com/zan8in/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3MeasureQResultAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://nvd.nist.gov/vuln/detail/CVE-2025-14185
- https://advisories.checkpoint.com/defense/advisories/public/2024/cpai-2024-0817.html/
---

# 用友u8 cloud 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FLm6-ZNo4Tn8K_W3D-b9geH9TQVXyDTf13IgkYa2OAXdUrAoP5CIpcjHZ6coDcnn_6_N1dt-vczyYv4OFuva) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：u8 cloud
- **收录日期**：2025-07-20
- **PoC 状态**：Not yet public

## 描述

用友u8 cloud 存在SQL注入漏洞，攻击者可以利用该漏洞获取数据库敏感信息，进而控制整个系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3uapbd.refdef.query%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/weixin_45790890/article/details/141966895
- https://mrxn.net/jswz/yonyou-u8cloud-MARosterPhotoServlet-sqli.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3approveservlet%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.mhtsec.com/309/
- https://xxhglzx.ayit.edu.cn/info/1019/1269.htm
- https://starmap.dbappsecurity.com.cn/info/7219
- https://comate.baidu.com/zh/page/vj2gzmux9gm
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3MultiRepChooseAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2724440.html
- https://www.cnblogs.com/0day-li/p/19007070
- https://juejin.cn/post/7317844669228302371
- https://www.ihonker.com/thread-32826-1-1.html
- https://mrxn.net/jswz/yonyou-u8cloud-QuerySoapServlet-sqli.html
- https://blog.csdn.net/qq_36618918/article/details/137913919
- https://cn-sec.com/archives/3137823.html
- https://github.com/zan8in/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3MeasureQResultAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://nvd.nist.gov/vuln/detail/CVE-2025-14185
- https://advisories.checkpoint.com/defense/advisories/public/2024/cpai-2024-0817.html/
