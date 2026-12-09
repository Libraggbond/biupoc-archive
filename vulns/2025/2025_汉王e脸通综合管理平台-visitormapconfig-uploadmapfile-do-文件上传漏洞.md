---
title: 汉王e脸通综合管理平台 /visitorMapConfig/uploadMapFile.do 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传,AI,HW-2025
vendor: 汉王
product: 汉王e脸通综合管理平台
published: '2025-07-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1LvGLgX34m_CIXRBo4kt1wvskWJPrFhaSAi15wmDpsHHOU34nz_61IrFE6rEOL_078XSE4edYHTEbLdp9bpQ99pCcX3dOMJffEwPIKbpzZdicQLHXyu54tw84gTZTtpmQZzvTZT7lzq_pZtQ9SqHjQ
references:
- https://mrxn.net/jswz/hanvon-efacego-uploadMapFile-upload-rce.html
- https://www.wlaqsys.com/archives/11669
- https://nosec.org/m/share/5890.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://www.secevery.com/toBugInfo?id=1916800796299411457
- https://cn-sec.com/archives/tag/%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E/page/2
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://mrxn.net/tag/%E6%BC%8F%E6%B4%9E/page/15
---

# 汉王e脸通综合管理平台 /visitorMapConfig/uploadMapFile.do 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1LvGLgX34m_CIXRBo4kt1wvskWJPrFhaSAi15wmDpsHHOU34nz_61IrFE6rEOL_078XSE4edYHTEbLdp9bpQ99pCcX3dOMJffEwPIKbpzZdicQLHXyu54tw84gTZTtpmQZzvTZT7lzq_pZtQ9SqHjQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传,AI,HW-2025
- **影响产品**：汉王e脸通综合管理平台
- **收录日期**：2025-07-07
- **PoC 状态**：Not yet public

## 描述

汉王e脸通综合管理平台是一款智能化的园区管理系统，提供多种功能以满足园区管理需求。该系统的 /visitorMapConfig/uploadMapFile.do 接口存在文件上传漏洞，攻击者可以利用该漏洞向服务器上传任意文件，从而可能导致服务器被完全控制，敏感数据泄露以及系统崩溃等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/hanvon-efacego-uploadMapFile-upload-rce.html
- https://www.wlaqsys.com/archives/11669
- https://nosec.org/m/share/5890.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://www.secevery.com/toBugInfo?id=1916800796299411457
- https://cn-sec.com/archives/tag/%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E/page/2
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://mrxn.net/tag/%E6%BC%8F%E6%B4%9E/page/15
