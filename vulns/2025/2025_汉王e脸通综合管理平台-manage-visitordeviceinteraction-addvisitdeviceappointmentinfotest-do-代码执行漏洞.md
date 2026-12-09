---
title: 汉王e脸通综合管理平台 /manage/visitorDeviceInteraction/addVisitDeviceAppointmentInfoTest.do 代码执行漏洞
cve: ''
severity: 严重
type: 代码执行,AI,HW-2025
vendor: 汉王
product: 汉王e脸通综合管理平台
published: '2025-07-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gIJEWMDUmzmH1m6Q4CHfdSjkDi2woEAGNSdv5Q_69NUQXAm6hI7XzbDE1H6aE44UeRHdKPWpK4aohPwKa78WC1ZoEzCJo7dfilaDA_eeyb3Q9E8A5kgCcxTqrojp7GrLLNvtnH6GG8OGGWCdr86H0zUFA_VBDh7jKycPCALcjKsnJZwwyhbikiqC2Cynag
references:
- https://mrxn.net/jswz/hanvon-efacego-addVisitDeviceAppointmentInfoTest-fastjson-rce.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
- https://mrxn.net/tag/%E6%BC%8F%E6%B4%9E/page/15
---

# 汉王e脸通综合管理平台 /manage/visitorDeviceInteraction/addVisitDeviceAppointmentInfoTest.do 代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gIJEWMDUmzmH1m6Q4CHfdSjkDi2woEAGNSdv5Q_69NUQXAm6hI7XzbDE1H6aE44UeRHdKPWpK4aohPwKa78WC1ZoEzCJo7dfilaDA_eeyb3Q9E8A5kgCcxTqrojp7GrLLNvtnH6GG8OGGWCdr86H0zUFA_VBDh7jKycPCALcjKsnJZwwyhbikiqC2Cynag) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码执行,AI,HW-2025
- **影响产品**：汉王e脸通综合管理平台
- **收录日期**：2025-07-08
- **PoC 状态**：Not yet public

## 描述

汉王e脸通综合管理平台是一款智能化的园区管理系统，提供多种功能以满足园区管理需求。该漏洞存在于{{{backquote}}}/manage/visitorDeviceInteraction/addVisitDeviceAppointmentInfoTest.do{{{backquote}}}接口中，攻击者可以通过构造恶意请求，利用反序列化漏洞执行任意代码，可能导致系统被完全控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/hanvon-efacego-addVisitDeviceAppointmentInfoTest-fastjson-rce.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
- https://mrxn.net/tag/%E6%BC%8F%E6%B4%9E/page/15
