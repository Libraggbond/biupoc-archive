---
title: 用友U8 Cloud系统 FilterCondAction存在SQL注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 用友
product: 用友U8 Cloud
published: '2025-07-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/eSIWbtx_IH4NpzGKA-oUBq7uJmhbSJb74zR1Uoug4NDzIur_S29hDTBrxcg8KrZVlsiVKofWAsDAgEHGe4YdePs1J-Q58K7gAzMIf2KYGzyrCX01Tg
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3MeasQueryConditionFrameAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://xxhglzx.ayit.edu.cn/info/1019/1269.htm
- https://starmap.dbappsecurity.com.cn/info/7219
- https://cn-sec.com/archives/2219979.html
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11
- https://bdziyi.com/58468/
- https://www.ddpoc.com/DVB-2024-7424.html
- https://blog.csdn.net/weixin_45790890/article/details/141966895
---

# 用友U8 Cloud系统 FilterCondAction存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/eSIWbtx_IH4NpzGKA-oUBq7uJmhbSJb74zR1Uoug4NDzIur_S29hDTBrxcg8KrZVlsiVKofWAsDAgEHGe4YdePs1J-Q58K7gAzMIf2KYGzyrCX01Tg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：用友U8 Cloud
- **收录日期**：2025-07-18
- **PoC 状态**：Not yet public

## 描述

用友U8 Cloud FilterCondAction 接口处存在SQL注入漏洞，未经身份验证的远程攻击者除了可以利用 SQL注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3MeasQueryConditionFrameAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://xxhglzx.ayit.edu.cn/info/1019/1269.htm
- https://starmap.dbappsecurity.com.cn/info/7219
- https://cn-sec.com/archives/2219979.html
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11
- https://bdziyi.com/58468/
- https://www.ddpoc.com/DVB-2024-7424.html
- https://blog.csdn.net/weixin_45790890/article/details/141966895
