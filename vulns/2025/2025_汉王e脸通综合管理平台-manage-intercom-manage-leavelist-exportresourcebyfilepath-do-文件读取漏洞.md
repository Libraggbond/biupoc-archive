---
title: 汉王e脸通综合管理平台 /manage/intercom/..;/..;/manage/leaveList/exportResourceByFilePath.do 文件读取漏洞
cve: ''
severity: 高危
type: HW-2025,文件读取
vendor: 汉王
product: 汉王e脸通综合管理平台
published: '2025-07-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_4qoFVAkq3hq45RYe9U5aNdzkCOzexcblp3dRyVeEYKP5sEfnDOBDgVRLmeL8H06M-ng1n3-8qg8DSkc9ZD9CXLfQ_X2IsH3kvusqYMSWkfz75cOvNqSE_M3a-rDrgF45K5sdLUnswyk7NsSNWLvx64Zxp-ABmbbb_EJbW73tvgGsYcj5e112DObSeE
references:
- https://mrxn.net/jswz/hanvon-efacego-leaveList-exportResourceByFilePath-fileread.html
- https://www.gm7.org/archives/2684
- https://ddpoc.com/DVB-2025-9661.html
- https://cn-sec.com/archives/4276674.html
- https://github.com/kk12-30/2025hvv
- https://nosec.org/m/share/5900.html
- https://cn-sec.com/archives/4296015.html
---

# 汉王e脸通综合管理平台 /manage/intercom/..;/..;/manage/leaveList/exportResourceByFilePath.do 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_4qoFVAkq3hq45RYe9U5aNdzkCOzexcblp3dRyVeEYKP5sEfnDOBDgVRLmeL8H06M-ng1n3-8qg8DSkc9ZD9CXLfQ_X2IsH3kvusqYMSWkfz75cOvNqSE_M3a-rDrgF45K5sdLUnswyk7NsSNWLvx64Zxp-ABmbbb_EJbW73tvgGsYcj5e112DObSeE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：HW-2025,文件读取
- **影响产品**：汉王e脸通综合管理平台
- **收录日期**：2025-07-19
- **PoC 状态**：Not yet public

## 描述

汉王e脸通综合管理平台的 /manage/intercom/..;/..;/manage/leaveList/exportResourceByFilePath.do 接口存在文件读取漏洞，攻击者可以通过发送特制的 GET 请求读取服务器上的任意文件，可能导致敏感信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/hanvon-efacego-leaveList-exportResourceByFilePath-fileread.html
- https://www.gm7.org/archives/2684
- https://ddpoc.com/DVB-2025-9661.html
- https://cn-sec.com/archives/4276674.html
- https://github.com/kk12-30/2025hvv
- https://nosec.org/m/share/5900.html
- https://cn-sec.com/archives/4296015.html
