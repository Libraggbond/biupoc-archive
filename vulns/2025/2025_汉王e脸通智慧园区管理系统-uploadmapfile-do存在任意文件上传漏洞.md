---
title: 汉王e脸通智慧园区管理系统 uploadMapFile.do存在任意文件上传漏洞
cve: ''
severity: 严重
type: 任意文件上传
vendor: 汉王
product: 汉王e脸通智慧园区管理系统
published: '2025-05-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/iMCSrm_QET0rTOs0XOKwwE9_yPeEhC78tmsyp9GTeMIZwA_-qZHABABX3ldU12lpU1fq68POgnI-gpU3Fg1lt6EowGRQR6XfGv8mVCI3jkhKfFYcpCVawqJQuE_pD-uhCGY3KHH42ywdBaq2GMoi
references:
- https://mrxn.net/jswz/hanvon-efacego-uploadMapFile-upload-rce.html
- https://www.wlaqsys.com/archives/11669
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://mrxn.net/tag/%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0/page/2
- https://cn-sec.com/archives/category/%E5%AE%89%E5%85%A8%E6%BC%8F%E6%B4%9E/page/145
---

# 汉王e脸通智慧园区管理系统 uploadMapFile.do存在任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iMCSrm_QET0rTOs0XOKwwE9_yPeEhC78tmsyp9GTeMIZwA_-qZHABABX3ldU12lpU1fq68POgnI-gpU3Fg1lt6EowGRQR6XfGv8mVCI3jkhKfFYcpCVawqJQuE_pD-uhCGY3KHH42ywdBaq2GMoi) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：任意文件上传
- **影响产品**：汉王e脸通智慧园区管理系统
- **收录日期**：2025-05-14
- **PoC 状态**：Not yet public

## 描述

汉王e脸通智慧园区管理系统 在uploadMapFile.do处没有严格限制上传文件类型导致任意文件上传，攻击者可以通过该漏洞上传任意文件获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/hanvon-efacego-uploadMapFile-upload-rce.html
- https://www.wlaqsys.com/archives/11669
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://mrxn.net/tag/%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0/page/2
- https://cn-sec.com/archives/category/%E5%AE%89%E5%85%A8%E6%BC%8F%E6%B4%9E/page/145
