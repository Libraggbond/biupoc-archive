---
title: 汉王e脸通综合管理平台 /manage/systemBlackList/queryBlackList.do SQL 注入漏洞
cve: ''
severity: 严重
type: AI,HW-2025,SQL注入
vendor: 汉王
product: 汉王e脸通综合管理平台
published: '2025-07-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/BZkfICFExfYN_EXMv1wpTWdo5L4MlyOHYUunB3jf5zQrDum5ZsgWN9AOqbSitk8uq_iNjZ14p4a9Mzky4IY_gHkF2HdCBnKa523c36B_N5t_3vLUUM39wCpYVVIHTIExsyCrWlfMeJWFb-cznzo
references:
- https://mrxn.net/jswz/hanvon-efacego-queryBlackList-sqli.html
- https://www.wlaqsys.com/archives/11619
- https://cn-sec.com/archives/4300614.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://cn-sec.com/archives/tag/%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E/page/28
- https://www.gm7.org/archives/95023
---

# 汉王e脸通综合管理平台 /manage/systemBlackList/queryBlackList.do SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BZkfICFExfYN_EXMv1wpTWdo5L4MlyOHYUunB3jf5zQrDum5ZsgWN9AOqbSitk8uq_iNjZ14p4a9Mzky4IY_gHkF2HdCBnKa523c36B_N5t_3vLUUM39wCpYVVIHTIExsyCrWlfMeJWFb-cznzo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：AI,HW-2025,SQL注入
- **影响产品**：汉王e脸通综合管理平台
- **收录日期**：2025-07-16
- **PoC 状态**：Not yet public

## 描述

汉王e脸通综合管理平台存在SQL注入漏洞，攻击者可以通过在 queryBlackList.do 接口的参数中注入恶意SQL语句，获取数据库中的敏感信息或对数据库进行未授权的操作，可能导致数据泄露、篡改等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/hanvon-efacego-queryBlackList-sqli.html
- https://www.wlaqsys.com/archives/11619
- https://cn-sec.com/archives/4300614.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://cn-sec.com/archives/tag/%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E/page/28
- https://www.gm7.org/archives/95023
