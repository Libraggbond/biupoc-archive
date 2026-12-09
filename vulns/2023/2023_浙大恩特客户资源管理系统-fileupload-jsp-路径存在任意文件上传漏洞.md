---
title: 浙大恩特客户资源管理系统 /fileupload.jsp 路径存在任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 浙大恩特
product: 客户资源管理系统
published: '2023-10-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/lEGipKngvLH18uAum6Y9YFuL56R54MV9oj1mDkfafXsiiDUwVJFrSgqe5hB07cLoEJswKr5SgT_k3UgYEunKowyQLcSVQxyFCnqsLdUDtfkJALzX10ePQIRGo2REOduXgy0m1muSiN3JUnpt6ZaTXoBvnbo
references:
- https://developer.aliyun.com/article/1376004
- https://www.ctfiot.com/144862.html
- https://blog.csdn.net/qq_44905116/article/details/137118512
- https://cn-sec.com/archives/2196260.html
- https://github.com/adysec/POC/blob/main/wpoc/%E6%B5%99%E5%A4%A7%E6%81%A9%E7%89%B9%E5%AE%A2%E6%88%B7%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E6%B5%99%E5%A4%A7%E6%81%A9%E7%89%B9%E5%AE%A2%E6%88%B7%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E5%92%8Csql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://stack.chaitin.com/techblog/detail/178
- https://blog.csdn.net/qq_36334672/article/details/135823143
- https://github.com/yujiangxian/pocwiki/blob/main/%E6%B5%99%E5%A4%A7%E6%81%A9%E7%89%B9CRM/%E6%B5%99%E5%A4%A7%E6%81%A9%E7%89%B9CRMfileupload.jsp%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/poc/DVB-2023-5393.html
- https://www.mhtsec.com/229/
- https://cn-sec.com/archives/2187140.html
- https://www.ddpoc.com/DVB-2024-7490.html
- https://cn-sec.com/archives/2205681.html
---

# 浙大恩特客户资源管理系统 /fileupload.jsp 路径存在任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lEGipKngvLH18uAum6Y9YFuL56R54MV9oj1mDkfafXsiiDUwVJFrSgqe5hB07cLoEJswKr5SgT_k3UgYEunKowyQLcSVQxyFCnqsLdUDtfkJALzX10ePQIRGo2REOduXgy0m1muSiN3JUnpt6ZaTXoBvnbo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：客户资源管理系统
- **收录日期**：2023-10-07
- **PoC 状态**：Not yet public

## 描述

浙大恩特客户资源管理系统 fileupload.jsp 存在任意文件上传漏洞，可导致系统被非法控制

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://developer.aliyun.com/article/1376004
- https://www.ctfiot.com/144862.html
- https://blog.csdn.net/qq_44905116/article/details/137118512
- https://cn-sec.com/archives/2196260.html
- https://github.com/adysec/POC/blob/main/wpoc/%E6%B5%99%E5%A4%A7%E6%81%A9%E7%89%B9%E5%AE%A2%E6%88%B7%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E6%B5%99%E5%A4%A7%E6%81%A9%E7%89%B9%E5%AE%A2%E6%88%B7%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E5%92%8Csql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://stack.chaitin.com/techblog/detail/178
- https://blog.csdn.net/qq_36334672/article/details/135823143
- https://github.com/yujiangxian/pocwiki/blob/main/%E6%B5%99%E5%A4%A7%E6%81%A9%E7%89%B9CRM/%E6%B5%99%E5%A4%A7%E6%81%A9%E7%89%B9CRMfileupload.jsp%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/poc/DVB-2023-5393.html
- https://www.mhtsec.com/229/
- https://cn-sec.com/archives/2187140.html
- https://www.ddpoc.com/DVB-2024-7490.html
- https://cn-sec.com/archives/2205681.html
