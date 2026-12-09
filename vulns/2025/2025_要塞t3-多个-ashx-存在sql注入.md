---
title: 要塞T3 多个.ashx 存在SQL注入
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 要塞T3
published: '2025-02-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XJ3O_KHCatcDlJjGdY2DfB3pw0fncd0tvCoNdDLKiP4VIr7O24W8b9E8YavWzmnlnEE8SaMS1rsuyivYNAad
references:
- https://www.ddpoc.com/DVB-2025-8783.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%A6%81%E5%A1%9ET3%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E8%A6%81%E5%A1%9ET3%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3Ajax_CheckMobileRepeat%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/jd_cx/article/details/148089343
- https://www.ddpoc.com/DVB-2025-8789.html
- https://www.ddpoc.com/DVB-2025-8790.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
---

# 要塞T3 多个.ashx 存在SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XJ3O_KHCatcDlJjGdY2DfB3pw0fncd0tvCoNdDLKiP4VIr7O24W8b9E8YavWzmnlnEE8SaMS1rsuyivYNAad) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：要塞T3
- **收录日期**：2025-02-18
- **PoC 状态**：Not yet public

## 描述

北京1039科技发展有限公司是驾校行业标准化软件产品的开发企业，是驾校信息化建设的重要合作伙伴。要塞T3是一款针对驾校业务流程、管理特点研发的轻量级网页版驾校管理系统，B/S构架,支持局域/广域网联网协同业务管理,应用方便、简单，广泛适用于外部网点比较多的分布式的驾校。北京1039科技发展有限公司要塞T3系统存在SQL注入，攻击者可利用该漏洞获取用户权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-8783.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%A6%81%E5%A1%9ET3%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E8%A6%81%E5%A1%9ET3%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3Ajax_CheckMobileRepeat%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/jd_cx/article/details/148089343
- https://www.ddpoc.com/DVB-2025-8789.html
- https://www.ddpoc.com/DVB-2025-8790.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
