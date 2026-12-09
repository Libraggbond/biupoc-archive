---
title: 用友NC及NC Cloud系统 Login 任意文件上传与读取漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 用友
product: 用友NC
published: '2025-07-14 17:19:57'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Zsb8U_i5xZaAiEmOuTOv7t17bdXXB4AYzb2fJA335OY2mf_ikMl_TXXta7456jOfkykxeQ2-hRWiGiFQ8pVmZTudqocwdOx08XVmQfLk9Q9XFFJs-l_OFXUwmDM
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E7%94%A8%E5%8F%8B-NC-Cloud-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CNVD-C-2023-76801.md
- https://www.cnblogs.com/pursue-security/p/17685176.html
- https://blog.csdn.net/qq_36618918/article/details/136510046
- https://zhuanlan.zhihu.com/p/2004168087210063567
- https://stack.chaitin.com/vuldb/detail/173502db-05bd-421b-a73a-2dc286f238f3
- https://www.saury.net/1267.html
- https://cn-sec.com/archives/2307250.html
- https://blog.csdn.net/commputermac/article/details/134298160
- https://mrxn.net/jswz/yonyou-ncc-LfwFileUploadServlet-rce.html
- https://zhuanlan.zhihu.com/p/647100945
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E7%94%A8%E5%8F%8B-NC-Cloud-jsinvoke-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/spmonkey/p/18013613
- https://www.cnblogs.com/pursue-security/p/17775858.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-Cloud%20uploadChunk%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
---

# 用友NC及NC Cloud系统 Login 任意文件上传与读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Zsb8U_i5xZaAiEmOuTOv7t17bdXXB4AYzb2fJA335OY2mf_ikMl_TXXta7456jOfkykxeQ2-hRWiGiFQ8pVmZTudqocwdOx08XVmQfLk9Q9XFFJs-l_OFXUwmDM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：用友NC
- **收录日期**：2025-07-14 17:19:57
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E7%94%A8%E5%8F%8B-NC-Cloud-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CNVD-C-2023-76801.md
- https://www.cnblogs.com/pursue-security/p/17685176.html
- https://blog.csdn.net/qq_36618918/article/details/136510046
- https://zhuanlan.zhihu.com/p/2004168087210063567
- https://stack.chaitin.com/vuldb/detail/173502db-05bd-421b-a73a-2dc286f238f3
- https://www.saury.net/1267.html
- https://cn-sec.com/archives/2307250.html
- https://blog.csdn.net/commputermac/article/details/134298160
- https://mrxn.net/jswz/yonyou-ncc-LfwFileUploadServlet-rce.html
- https://zhuanlan.zhihu.com/p/647100945
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E7%94%A8%E5%8F%8B-NC-Cloud-jsinvoke-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/spmonkey/p/18013613
- https://www.cnblogs.com/pursue-security/p/17775858.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-Cloud%20uploadChunk%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
