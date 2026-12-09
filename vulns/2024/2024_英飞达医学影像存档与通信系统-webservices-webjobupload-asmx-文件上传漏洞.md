---
title: 英飞达医学影像存档与通信系统 /webservices/WebJobUpload.asmx 文件上传漏洞
cve: ''
severity: 高危
type: 文件上传
vendor: ''
product: 英飞达
published: '2024-06-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/98SBBm3yilHOf5Ameho_6cQznetriHPTb76Qj4ZH1T60txhbAkFrgTceTiDyjzlNUU23jT4GnDoz4z7s7YJ7fQ78VfBAAlkY4aRWRaU6N5V42jbrFGNrHZmB1_A0IkBL3r7A6deWPGqhSM0JuUhs3G3K0Z-0OSs
references:
- https://gobysec.net/updates#Infinitt
---

# 英飞达医学影像存档与通信系统 /webservices/WebJobUpload.asmx 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/98SBBm3yilHOf5Ameho_6cQznetriHPTb76Qj4ZH1T60txhbAkFrgTceTiDyjzlNUU23jT4GnDoz4z7s7YJ7fQ78VfBAAlkY4aRWRaU6N5V42jbrFGNrHZmB1_A0IkBL3r7A6deWPGqhSM0JuUhs3G3K0Z-0OSs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件上传
- **影响产品**：英飞达
- **收录日期**：2024-06-07
- **PoC 状态**：Not yet public

## 描述

英飞达是一家专业开发医学影像系统的公司，成立于1994年，医学影像存档与通信系统 Picture Archiving and Communication System，由软件光盘、使用手册组成，组成模块包括影像采集模块、影像存储模块、影像浏览模块、影像输出模块。用于医疗图像的采集、存储、浏览、传输和输出。漏洞危害：其WebJobUpload.asmx接口存在任意文件上传漏洞，未经身份验证的恶意攻击者可以上传任意文件，进而控制服务器系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Infinitt
