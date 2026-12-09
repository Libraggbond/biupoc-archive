---
title: 深信服运维安全管理系统 getCmd 远程代码执行漏洞
cve: ''
severity: 严重
type: 命令注入
vendor: 深信服
product: 深信服运维安全管理系统
published: '2026-01-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/r2L6XV7AvIXv2a--pHuxRAP2AJLHhFbVLGY78Hxtun9RaPkvqyQpFo_zDpLHBQADqF9-_Fd8RkdyBlGgl2Z48mSJjlfMbvPzS3-UgQ3BdeFmuzkMikbxHapdmXE
references:
- https://github.com/master-abc/cve/issues/12
- https://www.sangfor.com.cn/sec_center/details/5802e177c6a84e1eb7389809936a13fc
- https://nvd.nist.gov/vuln/detail/CVE-2025-15501
- https://www.sentinelone.com/vulnerability-database/cve-2025-15501/
- https://github.com/master-abc/cve/issues/14
- https://vuldb.com/?id.340346
- https://www.sangfor.com.cn/sec_center
- https://blog.csdn.net/murphysec/article/details/149082475
---

# 深信服运维安全管理系统 getCmd 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/r2L6XV7AvIXv2a--pHuxRAP2AJLHhFbVLGY78Hxtun9RaPkvqyQpFo_zDpLHBQADqF9-_Fd8RkdyBlGgl2Z48mSJjlfMbvPzS3-UgQ3BdeFmuzkMikbxHapdmXE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令注入
- **影响产品**：深信服运维安全管理系统
- **收录日期**：2026-01-15
- **PoC 状态**：Not yet public

## 描述

深信服运维安全管理系统接口 getCmd 未对传入的参数进行校验，导致在堡垒机设备服务器执行任意命令，可写入webshell获取服务器远程控制权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/master-abc/cve/issues/12
- https://www.sangfor.com.cn/sec_center/details/5802e177c6a84e1eb7389809936a13fc
- https://nvd.nist.gov/vuln/detail/CVE-2025-15501
- https://www.sentinelone.com/vulnerability-database/cve-2025-15501/
- https://github.com/master-abc/cve/issues/14
- https://vuldb.com/?id.340346
- https://www.sangfor.com.cn/sec_center
- https://blog.csdn.net/murphysec/article/details/149082475
