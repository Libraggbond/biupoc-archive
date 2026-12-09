---
title: 金和OA C6 Fileupload/Upload.ashx 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 金和
product: 金和OA
published: '2025-05-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/cz3oFVhQ6JiLrrHMVcVlAznS8vXSkRA5KRbD_E6gdioTcJ6KY7NMAHOPleiFlIvNBs1SUnfgkYPOyr-kdqkhAenRMQfyXYG_ACLNefKwxHUIqg
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA_jc6_ntko-upload%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_36618918/article/details/135422099
- https://cn-sec.com/archives/2397548.html
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA_jc6_Upload%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0.md
- https://blog.csdn.net/qq_36618918/article/details/135480731
- https://github.com/zan8in/pocwiki/blob/main/%E9%87%91%E5%92%8COA_uploadfileeditorsave%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/weixin_43167326/article/details/135713740
- https://cn-sec.com/archives/2426826.html
- https://github.com/xingchennb/POC-/blob/main/%E9%87%91%E5%92%8COA_uploadfileeditorsave%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
---

# 金和OA C6 Fileupload/Upload.ashx 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cz3oFVhQ6JiLrrHMVcVlAznS8vXSkRA5KRbD_E6gdioTcJ6KY7NMAHOPleiFlIvNBs1SUnfgkYPOyr-kdqkhAenRMQfyXYG_ACLNefKwxHUIqg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：金和OA
- **收录日期**：2025-05-14
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA_jc6_ntko-upload%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_36618918/article/details/135422099
- https://cn-sec.com/archives/2397548.html
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA_jc6_Upload%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0.md
- https://blog.csdn.net/qq_36618918/article/details/135480731
- https://github.com/zan8in/pocwiki/blob/main/%E9%87%91%E5%92%8COA_uploadfileeditorsave%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/weixin_43167326/article/details/135713740
- https://cn-sec.com/archives/2426826.html
- https://github.com/xingchennb/POC-/blob/main/%E9%87%91%E5%92%8COA_uploadfileeditorsave%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
