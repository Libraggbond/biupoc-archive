---
title: 汉王e脸通综合管理平台 /manage/dgmCommand/finishRegister.do/..;/..;/systemBlackList/uploadBlackListFile.do 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传,HW-2025
vendor: 汉王
product: 汉王e脸通
published: '2025-07-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4TTkc4v0mWZ3sCD3orRUBPi4O46aC5ngk0h8yZbcmW0d-CnNBFNNtVw3c2VX8gMfg_mrHd7mOngFVg5YbFufJ0iCOjy8NsSsIct0em5z1umh72No6aXKMghytzaWpSUYJdazr4UXg646Y_2d2ESbqPoTwJ2f_tNCjGcewAY8BOUrLJZXKkAXrNnt9RBkNux7AOrj
references:
- https://www.secevery.com/toBugInfo?id=1916800796299411457
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://cn-sec.com/archives/tag/%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E/page/2
- https://mrxn.net/author/1/page/17
- https://github.com/kk12-30/2025hvv
- https://nosec.org/m/share/5908.html
---

# 汉王e脸通综合管理平台 /manage/dgmCommand/finishRegister.do/..;/..;/systemBlackList/uploadBlackListFile.do 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4TTkc4v0mWZ3sCD3orRUBPi4O46aC5ngk0h8yZbcmW0d-CnNBFNNtVw3c2VX8gMfg_mrHd7mOngFVg5YbFufJ0iCOjy8NsSsIct0em5z1umh72No6aXKMghytzaWpSUYJdazr4UXg646Y_2d2ESbqPoTwJ2f_tNCjGcewAY8BOUrLJZXKkAXrNnt9RBkNux7AOrj) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传,HW-2025
- **影响产品**：汉王e脸通
- **收录日期**：2025-07-29
- **PoC 状态**：Not yet public

## 描述

汉王e脸通综合管理平台是一款用于智慧园区管理的系统。该平台的 /systemBlackList/uploadBlackListFile.do 接口存在任意文件上传漏洞，攻击者可以通过该漏洞上传恶意文件（如webshell），从而在服务器上执行任意代码，可能导致服务器被完全控制、敏感数据泄露或系统崩溃等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1916800796299411457
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://cn-sec.com/archives/tag/%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E/page/2
- https://mrxn.net/author/1/page/17
- https://github.com/kk12-30/2025hvv
- https://nosec.org/m/share/5908.html
