---
title: 浪潮GSP企业管理软件 /cwbase/service/qyzj/AllotOrderSrv.asmx 命令执行漏洞
cve: ''
severity: 高危
type: 命令执行,HW-2025
vendor: 浪潮
product: 浪潮GSP企业管理软件
published: '2025-11-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/l4YDTJhq3vEq7CbXi-Ytf3PcGtkHROhwbxs7wjjgleGsh1sKgYi90uBWmouUWlABgKscBRDnFfZeWRF5RV4eUxnWO1oWTKsbRuYikOAEZPCu6GXglbIjclFWX3_F1WfHV1ga09KuxPycYRGwBB0LxZM
references:
- https://github.com/ibaiw/2024Hvv/blob/main/%E6%B5%AA%E6%BD%AEGS%E4%BC%81%E4%B8%9A%E7%AE%A1%E7%90%86%E8%BD%AF%E4%BB%B6%E5%A4%9A%E5%A4%84%20.NET%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96RCE%E6%BC%8F%E6%B4%9Epoc2.md
- https://blog.csdn.net/wuwenshequ/article/details/141646367
- https://cn-sec.com/archives/3011481.html
- https://blog.csdn.net/user_hs/article/details/145191828
- https://mdr.skyeye.qianxin.com/forum/article/757
- https://www.gm7.org/archives/32778
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
- https://deded.de/upload/hw%E6%BC%8F%E6%B4%9E%EF%BC%88%E7%9C%9F%EF%BC%89by%20AdySec_%E5%89%AF%E6%9C%AC%20(1).xlsx
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.10
---

# 浪潮GSP企业管理软件 /cwbase/service/qyzj/AllotOrderSrv.asmx 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/l4YDTJhq3vEq7CbXi-Ytf3PcGtkHROhwbxs7wjjgleGsh1sKgYi90uBWmouUWlABgKscBRDnFfZeWRF5RV4eUxnWO1oWTKsbRuYikOAEZPCu6GXglbIjclFWX3_F1WfHV1ga09KuxPycYRGwBB0LxZM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：命令执行,HW-2025
- **影响产品**：浪潮GSP企业管理软件
- **收录日期**：2025-11-28
- **PoC 状态**：Not yet public

## 描述

浪潮GSP企业管理软件是一款企业管理系统，广泛应用于企业的财务、供应链和人力资源管理中。该漏洞存在于/cwbase/service/qyzj/AllotOrderSrv.asmx接口中，攻击者可以通过发送特制的SOAP请求，利用漏洞执行任意代码，可能导致服务器被完全控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/ibaiw/2024Hvv/blob/main/%E6%B5%AA%E6%BD%AEGS%E4%BC%81%E4%B8%9A%E7%AE%A1%E7%90%86%E8%BD%AF%E4%BB%B6%E5%A4%9A%E5%A4%84%20.NET%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96RCE%E6%BC%8F%E6%B4%9Epoc2.md
- https://blog.csdn.net/wuwenshequ/article/details/141646367
- https://cn-sec.com/archives/3011481.html
- https://blog.csdn.net/user_hs/article/details/145191828
- https://mdr.skyeye.qianxin.com/forum/article/757
- https://www.gm7.org/archives/32778
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
- https://deded.de/upload/hw%E6%BC%8F%E6%B4%9E%EF%BC%88%E7%9C%9F%EF%BC%89by%20AdySec_%E5%89%AF%E6%9C%AC%20(1).xlsx
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.10
