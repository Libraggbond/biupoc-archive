---
title: 东胜物流软件 /Account/Chfee_payapplication/FileUpload 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 东胜
product: 东胜物流软件
published: '2026-01-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Lf4eeaboG3gBFtp_YqDIZYCHCCl4fFy83SDODk1FCZawalJDLv8kqDyJm-yP5qLjTmp6BEWkC3TOVNwu_9ZTG9FD9K-aIDb4NdHdMq-bSlZJelmgGs-P1BKKvNXSy-6Ep6zf5OKhi8Z7
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6CertUpload%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://github.com/Nriver/wy876-POC
- https://github.com/adysec/POC
- https://mrxn.net/jswz/dongsheng-SoftMng-FileInputHandler-Upload-RCE.html
- https://mrxn.net/jswz/dongsheng-CommMng-Print-UploadMailFile-RCE.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://github.com/plbplbp/loudong001
- https://blog.csdn.net/2302_80935968/article/details/137748685
---

# 东胜物流软件 /Account/Chfee_payapplication/FileUpload 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Lf4eeaboG3gBFtp_YqDIZYCHCCl4fFy83SDODk1FCZawalJDLv8kqDyJm-yP5qLjTmp6BEWkC3TOVNwu_9ZTG9FD9K-aIDb4NdHdMq-bSlZJelmgGs-P1BKKvNXSy-6Ep6zf5OKhi8Z7) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：东胜物流软件
- **收录日期**：2026-01-30
- **PoC 状态**：Not yet public

## 描述

东胜物流软件系统中，/Account/Chfee_payapplication/FileUpload 接口存在文件上传漏洞，该接口在处理用户上传文件时缺乏有效的类型校验和安全限制，攻击者可构造恶意请求上传任意文件，从而在服务器上执行恶意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6CertUpload%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://github.com/Nriver/wy876-POC
- https://github.com/adysec/POC
- https://mrxn.net/jswz/dongsheng-SoftMng-FileInputHandler-Upload-RCE.html
- https://mrxn.net/jswz/dongsheng-CommMng-Print-UploadMailFile-RCE.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://github.com/plbplbp/loudong001
- https://blog.csdn.net/2302_80935968/article/details/137748685
