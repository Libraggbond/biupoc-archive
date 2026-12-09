---
title: 金和JC6 /jc6/servlet/PathFile?GetUrl 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取,HW-2025
vendor: 金和
product: 金和JC6
published: '2025-07-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Yf6XmI81leDDMCqEi_EGY1stDpdz7Q-UgwFltpu3qprTjsjrv4KFDYo_8iiK6a96bxIwuVfvb3JNbs-eHH7fLiqRomXrevtm1vYXq1IJmKIUyG1w
references:
- https://cn-sec.com/archives/4156777.html
- https://nosec.org/m/share/5892.html
- https://cn-sec.com/archives/4294684.html
- https://blog.csdn.net/jjjj1029056414/article/details/135614651
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA_C6_UploadFileDownLoadnew%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
---

# 金和JC6 /jc6/servlet/PathFile?GetUrl 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Yf6XmI81leDDMCqEi_EGY1stDpdz7Q-UgwFltpu3qprTjsjrv4KFDYo_8iiK6a96bxIwuVfvb3JNbs-eHH7fLiqRomXrevtm1vYXq1IJmKIUyG1w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取,HW-2025
- **影响产品**：金和JC6
- **收录日期**：2025-07-09
- **PoC 状态**：Not yet public

## 描述

金和网络的金和OA系统存在XML实体注入漏洞。攻击者可以通过向{{{backquote}}}/jc6/servlet/PathFile?GetUrl{{{backquote}}}接口发送特制的XML数据，利用该漏洞读取服务器上的任意文件内容，从而导致敏感信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/4156777.html
- https://nosec.org/m/share/5892.html
- https://cn-sec.com/archives/4294684.html
- https://blog.csdn.net/jjjj1029056414/article/details/135614651
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA_C6_UploadFileDownLoadnew%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
