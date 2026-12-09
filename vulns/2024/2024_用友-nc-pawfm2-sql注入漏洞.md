---
title: 用友 NC PaWfm2 SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友NC
published: '2024-05-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/MjpeKutNFxWzr93_IV9Y-aWJ0MO9Sp_JZRhQHHyDnOCX3HpewQBrpWBIXsGytOoRh8A9C39xrlkJ
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E6%8E%A5%E5%8F%A3PaWfm%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-6700.html
- https://www.ddpoc.com/DVB-2025-10142.html
- https://mdr.skyeye.qianxin.com/forum/share/3058
- https://github.com/hackoadmin/POC2/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E6%8E%A5%E5%8F%A3PaWfm%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://kalilinuxtutorials.com/2024-poclib/
- https://blog.csdn.net/shangguanliubei/article/details/140662626
---

# 用友 NC PaWfm2 SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MjpeKutNFxWzr93_IV9Y-aWJ0MO9Sp_JZRhQHHyDnOCX3HpewQBrpWBIXsGytOoRh8A9C39xrlkJ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友NC
- **收录日期**：2024-05-06
- **PoC 状态**：Not yet public

## 描述

NC系统PaWfm2接口中的proDefPk参数存在sql注入漏洞，从而窃取服务器的敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E6%8E%A5%E5%8F%A3PaWfm%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-6700.html
- https://www.ddpoc.com/DVB-2025-10142.html
- https://mdr.skyeye.qianxin.com/forum/share/3058
- https://github.com/hackoadmin/POC2/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E6%8E%A5%E5%8F%A3PaWfm%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://kalilinuxtutorials.com/2024-poclib/
- https://blog.csdn.net/shangguanliubei/article/details/140662626
