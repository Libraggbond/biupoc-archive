---
title: 畅捷通 T+ /Ufida.T.CodeBehind.DR.Member.MemberIntegral.ME_MemberIntegral_IntegralAdjust,App_Code.ashx 反序列化漏洞
cve: ''
severity: 严重
type: 命令执行,两高一弱
vendor: 用友
product: 畅捷通T+
published: '2025-02-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ovApJweQVAtayWNjg4BgxmLHNvJ78zXxl6VJxg4XhtOc3nJMQtT5JtNp4PpqqkiGq_RrHqgjMQa_Kjez73ZMRnIIqrruMjarfHDmz4A-JzK0MLYohjlnAYo88xSM7oNtalh2Tp2iGLos_mvk6LVYE6VDB3I6bDwHKeSV
references:
- https://ddpoc.com/DVB-2025-10106.html
- https://idocdown.com/app/articles/blogs/detail/11952
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.10
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11
---

# 畅捷通 T+ /Ufida.T.CodeBehind.DR.Member.MemberIntegral.ME_MemberIntegral_IntegralAdjust,App_Code.ashx 反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ovApJweQVAtayWNjg4BgxmLHNvJ78zXxl6VJxg4XhtOc3nJMQtT5JtNp4PpqqkiGq_RrHqgjMQa_Kjez73ZMRnIIqrruMjarfHDmz4A-JzK0MLYohjlnAYo88xSM7oNtalh2Tp2iGLos_mvk6LVYE6VDB3I6bDwHKeSV) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行,两高一弱
- **影响产品**：畅捷通T+
- **收录日期**：2025-02-28
- **PoC 状态**：Not yet public

## 描述

畅捷通 T+ 是一款基于互联网的新型企业管理软件，功能模块包括：财务管理、采购管理、库存管理等。主要针对中小型工贸和商贸企业的财务业务一体化应用，融入了社交化、移动化、物联网、电子商务、互联网信息订阅等元素。畅捷通 T+ 存在.net反序列化漏洞，未经过身份认证的攻击者可以通过构造恶意的序列化请求在目标服务器上执行任意命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2025-10106.html
- https://idocdown.com/app/articles/blogs/detail/11952
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.10
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11
