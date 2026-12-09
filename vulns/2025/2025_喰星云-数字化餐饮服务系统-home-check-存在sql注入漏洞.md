---
title: 喰星云·数字化餐饮服务系统 home_check 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 娠星云 数字化餐饮服务系统
published: '2025-12-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5faE2TkHbr1vgs1cBJtRJk0c6K1PmreQ380eOxEozp_I0YMBDi74LRIax-eBOmv-IkXF_MvnMYGBA6TloEEniAJH8D_eU-um1lobNEoXaHP-7fg7yJqDRU4QvzBcrQKONaw
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%96%B0%E6%98%9F%E4%BA%91%C2%B7%E6%95%B0%E5%AD%97%E5%8C%96%E9%A4%90%E9%A5%AE%E6%9C%8D%E5%8A%A1%E7%B3%BB%E7%BB%9F/%E5%96%B0%E6%98%9F%E4%BA%91%C2%B7%E6%95%B0%E5%AD%97%E5%8C%96%E9%A4%90%E9%A5%AE%E6%9C%8D%E5%8A%A1%E7%B3%BB%E7%BB%9Fhome_check%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5.md
- https://www.ddpoc.com/DVB-2025-10422.html
- https://zhuanlan.zhihu.com/p/1990942848875528611
- https://github.com/hack007x/veil_poc
- https://cn-sec.com/archives/3078954.html
---

# 喰星云·数字化餐饮服务系统 home_check 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5faE2TkHbr1vgs1cBJtRJk0c6K1PmreQ380eOxEozp_I0YMBDi74LRIax-eBOmv-IkXF_MvnMYGBA6TloEEniAJH8D_eU-um1lobNEoXaHP-7fg7yJqDRU4QvzBcrQKONaw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：娠星云 数字化餐饮服务系统
- **收录日期**：2025-12-08
- **PoC 状态**：Not yet public

## 描述

该系统home/check接口未授权存在sql注入，攻击者可利用此漏洞获取数据库中敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%96%B0%E6%98%9F%E4%BA%91%C2%B7%E6%95%B0%E5%AD%97%E5%8C%96%E9%A4%90%E9%A5%AE%E6%9C%8D%E5%8A%A1%E7%B3%BB%E7%BB%9F/%E5%96%B0%E6%98%9F%E4%BA%91%C2%B7%E6%95%B0%E5%AD%97%E5%8C%96%E9%A4%90%E9%A5%AE%E6%9C%8D%E5%8A%A1%E7%B3%BB%E7%BB%9Fhome_check%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5.md
- https://www.ddpoc.com/DVB-2025-10422.html
- https://zhuanlan.zhihu.com/p/1990942848875528611
- https://github.com/hack007x/veil_poc
- https://cn-sec.com/archives/3078954.html
