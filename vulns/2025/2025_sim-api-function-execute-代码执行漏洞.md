---
title: SIM /api/function/execute 代码执行漏洞
cve: ''
severity: 严重
type: 代码执行,热点
vendor: ''
product: SIM
published: '2025-09-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Hoyoz0WqtkqMmfPU6UBX2Cv2NZPDtM5UI-dTOoHijX8m73AXyjsWCuQQi8BsCyVQeavLl1e5eIhn6r7cT25mum91Li6D
references:
- https://www.cnblogs.com/gobybot/p/archive/2025/09/09
- https://adg.csdn.net/6970a97d437a6b40336b19bb.html
- https://cve.imfht.com/intel/454919?lang=en
- https://cve.imfht.com/detail/CVE-2025-10097
- https://www.cnblogs.com/gobybot/p/19082593
---

# SIM /api/function/execute 代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Hoyoz0WqtkqMmfPU6UBX2Cv2NZPDtM5UI-dTOoHijX8m73AXyjsWCuQQi8BsCyVQeavLl1e5eIhn6r7cT25mum91Li6D) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码执行,热点
- **影响产品**：SIM
- **收录日期**：2025-09-09
- **PoC 状态**：Not yet public

## 描述

SIM 项目的 /api/function/execute 接口允许可控输入 code 参数被传入后直接在服务器端执行，导致远程任意代码执行（RCE）,攻击者无需认证即可通过构造恶意 JSON 请求触发该接口执行任意命令

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/gobybot/p/archive/2025/09/09
- https://adg.csdn.net/6970a97d437a6b40336b19bb.html
- https://cve.imfht.com/intel/454919?lang=en
- https://cve.imfht.com/detail/CVE-2025-10097
- https://www.cnblogs.com/gobybot/p/19082593
