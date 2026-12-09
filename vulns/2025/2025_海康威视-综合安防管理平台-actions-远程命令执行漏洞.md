---
title: 海康威视-综合安防管理平台 actions 远程命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: 海康威视
product: 海康威视综合安防管理平台
published: '2025-05-21 18:21:12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uI1kp9OdVVHcHTwu6vSyWo-6WievYTIky18lSdeyqgmXRcI6kABrxSRWag8ytgrVZo40wRqogp3cqPu_tJqOtj5Y_eYD_0KCOTwb_lxgm7h5ItGGsVa81ISxuSVPceKkfA
references:
- https://www.hikvision.com/cn/support/CybersecurityCenter/SecurityNotices/2025-01/
- https://github.com/adysec/POC/blob/main/wpoc/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0keepAlive%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/xiayu729100940/article/details/139810232
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/HIKVISION-%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0-applyCT-Fastjson%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://stack.chaitin.com/vuldb/detail/0467826f-4eee-4e33-9933-dd2fa609cc9f
- https://cn-sec.com/archives/3010633.html
- https://zhuanlan.zhihu.com/p/625211126
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-33192
- https://github.com/hackoadmin/POC2/blob/main/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0licenseExpire%E5%AD%98%E5%9C%A8%E5%89%8D%E5%8F%B0%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://peiqi.wgpsec.org/wiki/iot/HIKVISION/HIKVISION%20%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%20applyCT%20Fastjson%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-34067
- https://github.com/advisories/GHSA-ch97-xgvh-p6mh
---

# 海康威视-综合安防管理平台 actions 远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uI1kp9OdVVHcHTwu6vSyWo-6WievYTIky18lSdeyqgmXRcI6kABrxSRWag8ytgrVZo40wRqogp3cqPu_tJqOtj5Y_eYD_0KCOTwb_lxgm7h5ItGGsVa81ISxuSVPceKkfA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：海康威视综合安防管理平台
- **收录日期**：2025-05-21 18:21:12
- **PoC 状态**：Not yet public

## 描述

命令执行漏洞是指攻击者通过构造特定的请求，使得服务器端执行非预期的命令，从而可能导致未授权的数据访问、权限提升、服务中断等严重后果。这种漏洞通常由于应用程序对用户输入的验证不充分或者对外部命令调用缺乏必要的安全控制而产生。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.hikvision.com/cn/support/CybersecurityCenter/SecurityNotices/2025-01/
- https://github.com/adysec/POC/blob/main/wpoc/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0keepAlive%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/xiayu729100940/article/details/139810232
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/HIKVISION-%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0-applyCT-Fastjson%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://stack.chaitin.com/vuldb/detail/0467826f-4eee-4e33-9933-dd2fa609cc9f
- https://cn-sec.com/archives/3010633.html
- https://zhuanlan.zhihu.com/p/625211126
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-33192
- https://github.com/hackoadmin/POC2/blob/main/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0licenseExpire%E5%AD%98%E5%9C%A8%E5%89%8D%E5%8F%B0%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://peiqi.wgpsec.org/wiki/iot/HIKVISION/HIKVISION%20%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%20applyCT%20Fastjson%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-34067
- https://github.com/advisories/GHSA-ch97-xgvh-p6mh
