---
title: 北京蓝卡科技股份有限公司 getPageDataBySql 存在SQL注入
cve: ''
severity: 中危
type: SQL注入
vendor: ''
product: 北京蓝卡科技股份有限公司
published: '2025-11-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/oKXafOom2pbYuCmPn3eDVHI09hGxzvELcOn9xrmtC1FSKIHDaC3l4S12Gwskjxij3mouGzrfngknPrET-1g0Av0V5ZnmGdax7lkiwjx-kdt2sSci_VqMKtOzF5tt9o27
references:
- https://ddpoc.com/DVB-2025-10385.html
---

# 北京蓝卡科技股份有限公司 getPageDataBySql 存在SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oKXafOom2pbYuCmPn3eDVHI09hGxzvELcOn9xrmtC1FSKIHDaC3l4S12Gwskjxij3mouGzrfngknPrET-1g0Av0V5ZnmGdax7lkiwjx-kdt2sSci_VqMKtOzF5tt9o27) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：北京蓝卡科技股份有限公司
- **收录日期**：2025-11-26
- **PoC 状态**：Not yet public

## 描述

北京蓝卡科技股份有限公司无人值守停车场系统getPageDataBySql未采用身份认证，导致攻击者可以任意执行SQL语句，通过SQL语句最终可以获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2025-10385.html
