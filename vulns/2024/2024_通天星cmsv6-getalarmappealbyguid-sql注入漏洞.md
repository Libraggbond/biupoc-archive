---
title: 通天星CMSV6 getAlarmAppealByGuid SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 通天星CMS V6
published: '2024-08-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XsM-nKRoSuz45FO2HRy5So-aMlgUUcYdhPey0WWGQ97Squh4VoEerDjz_4C3uKPxkE3-sXVTDBsupLt1BN-HnFN3lAPEjiNR05te74JA
references:
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E9%80%9A%E5%A4%A9%E6%98%9F/%E9%80%9A%E5%A4%A9%E6%98%9FCMSV6%E8%BD%A6%E8%BD%BD%E5%AE%9A%E4%BD%8D%E7%9B%91%E6%8E%A7%E5%B9%B3%E5%8F%B0getAlarmAppealByGuid%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3146526.html
- https://www.ddpoc.com/DVB-2024-7520.html
- https://cn-sec.com/archives/3151807.html
- https://cn-sec.com/archives/3146879.html
- https://cn-sec.com/archives/3113277.html
- https://github.com/Co5mos/nuclei-tps/blob/main/http/vulnerabilities/tongtianxing/tongtianxing-cmsv6-getalarmappealbyguid-sqli.yaml
- https://github.com/eeeeeeeeee-code/POC
- https://github.com/dontian122/POC
- https://github.com/CrackerCat/wy876-wiki
- https://github.com/zan8in/wy876-POC/blob/main/%E9%80%9A%E5%A4%A9%E6%98%9F/%E9%80%9A%E5%A4%A9%E6%98%9FCMSV6%E8%BD%A6%E8%BD%BD%E5%AE%9A%E4%BD%8D%E7%9B%91%E6%8E%A7%E5%B9%B3%E5%8F%B0getAlarmAppealByGuid%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://rivers.chaitin.cn/blog/cq9410p0lnechd242ll0
- https://blog.csdn.net/baidu_25299117/article/details/140690863
---

# 通天星CMSV6 getAlarmAppealByGuid SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XsM-nKRoSuz45FO2HRy5So-aMlgUUcYdhPey0WWGQ97Squh4VoEerDjz_4C3uKPxkE3-sXVTDBsupLt1BN-HnFN3lAPEjiNR05te74JA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：通天星CMS V6
- **收录日期**：2024-08-29
- **PoC 状态**：Not yet public

## 描述

通天星CMSV6系统存在SQL注入漏洞。该漏洞出现在 /alarm_appeal/getAlarmAppealByGuid;downloadLogger.action 路径下的 guid 参数中，攻击者可以通过在注入恶意SQL代码来操纵数据库。在成功利用此漏洞后，攻击者不仅可以读取、修改或删除数据库中的敏感数据，还可能进一步获取数据库服务器的系统权限，执行系统命令，从而对整个系统造成更广泛的破坏和控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Sec-Fork/POC-20250106/blob/main/%E9%80%9A%E5%A4%A9%E6%98%9F/%E9%80%9A%E5%A4%A9%E6%98%9FCMSV6%E8%BD%A6%E8%BD%BD%E5%AE%9A%E4%BD%8D%E7%9B%91%E6%8E%A7%E5%B9%B3%E5%8F%B0getAlarmAppealByGuid%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3146526.html
- https://www.ddpoc.com/DVB-2024-7520.html
- https://cn-sec.com/archives/3151807.html
- https://cn-sec.com/archives/3146879.html
- https://cn-sec.com/archives/3113277.html
- https://github.com/Co5mos/nuclei-tps/blob/main/http/vulnerabilities/tongtianxing/tongtianxing-cmsv6-getalarmappealbyguid-sqli.yaml
- https://github.com/eeeeeeeeee-code/POC
- https://github.com/dontian122/POC
- https://github.com/CrackerCat/wy876-wiki
- https://github.com/zan8in/wy876-POC/blob/main/%E9%80%9A%E5%A4%A9%E6%98%9F/%E9%80%9A%E5%A4%A9%E6%98%9FCMSV6%E8%BD%A6%E8%BD%BD%E5%AE%9A%E4%BD%8D%E7%9B%91%E6%8E%A7%E5%B9%B3%E5%8F%B0getAlarmAppealByGuid%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://rivers.chaitin.cn/blog/cq9410p0lnechd242ll0
- https://blog.csdn.net/baidu_25299117/article/details/140690863
