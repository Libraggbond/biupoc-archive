---
title: 月子会所ERP管理云平台 /Page/ContractManager/ashx/Handler.ashx 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 月子会所ERP
published: '2026-04-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/hdjv-SJ4ddwcF1lXIHxq04qD09IbXy9oYFieZE5L5ujYvJK_elj_pkuRXBT8_6hR6HpC8a62tS7Cbjt-o1uNd3L2CVe1EYkVqUUY68cFFOqxhqUaoOeea8LkdtwERgfdRn3KCkR-Y5hK5qe_HD_Odstu
references:
- https://mrxn.net/jswz/mamabaohe-ContractManager-rce.html
- https://cn-sec.com/archives/3759044.html
- https://github.com/mr-xn/penetration_testing_poc
- https://cn-sec.com/archives/3186864.html
- https://mrxn.net/jswz/mamabaohe-ICManager-rce.html
- https://github.com/eeeeeeeeee-code/POC
---

# 月子会所ERP管理云平台 /Page/ContractManager/ashx/Handler.ashx 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hdjv-SJ4ddwcF1lXIHxq04qD09IbXy9oYFieZE5L5ujYvJK_elj_pkuRXBT8_6hR6HpC8a62tS7Cbjt-o1uNd3L2CVe1EYkVqUUY68cFFOqxhqUaoOeea8LkdtwERgfdRn3KCkR-Y5hK5qe_HD_Odstu) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：月子会所ERP
- **收录日期**：2026-04-10
- **PoC 状态**：Not yet public

## 描述

月子会所ERP管理云平台 /Page/ContractManager/ashx/Handler.ashx&nbsp;接口在文件上传过程中，未对上传文件的类型、扩展名及内容进行充分的安全校验与过滤，导致攻击者可以上传包含恶意代码的apsx等WebShell文件。该漏洞可导致攻击者完全控制服务器，窃取敏感数据或作为进一步内网渗透的跳板，利用门槛低且危害极大，建议相关单位立即排查并修复此高危漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/mamabaohe-ContractManager-rce.html
- https://cn-sec.com/archives/3759044.html
- https://github.com/mr-xn/penetration_testing_poc
- https://cn-sec.com/archives/3186864.html
- https://mrxn.net/jswz/mamabaohe-ICManager-rce.html
- https://github.com/eeeeeeeeee-code/POC
