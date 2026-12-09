---
title: 金同方月子会所ERP BindRoomListData.ashx SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 金同方月子会所ERP
published: '2021-09-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/42EtSrUunhnHhcblrH9kTVsciZjOiJ-1YZKT6cXrHCwNWtSOTWfEdeOnaBq_637ZR2GUy8289RyrbbVJtxUf5xp9qX-kDxW8_NqKCbe4h--gWKLcGh6Q1f0
references:
- https://www.ddpoc.com/DVB-2021-2811.html
---

# 金同方月子会所ERP BindRoomListData.ashx SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/42EtSrUunhnHhcblrH9kTVsciZjOiJ-1YZKT6cXrHCwNWtSOTWfEdeOnaBq_637ZR2GUy8289RyrbbVJtxUf5xp9qX-kDxW8_NqKCbe4h--gWKLcGh6Q1f0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：金同方月子会所ERP
- **收录日期**：2021-09-22
- **PoC 状态**：Not yet public

## 描述

武汉金同方科技有限公司坐落于中国武汉光谷东湖高新区,主要是提供一站式O2O母婴护理移动服务平台。旗下月子会所ERP路径/Page/SalerManager/ashx/BindRoomListData.ashx文件存在sql注入漏洞，攻击者可利用该漏洞获取数据库敏感信息并控制服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2811.html
