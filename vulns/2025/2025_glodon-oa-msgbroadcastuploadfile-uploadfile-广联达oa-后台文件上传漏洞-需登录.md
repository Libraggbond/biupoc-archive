---
title: 'glodon-oa-msgbroadcastuploadfile-uploadfile: 广联达oa 后台文件上传漏洞 (需登录)'
cve: ''
severity: 高危
type: ''
vendor: 广联达
product: 广联达oa
published: '2025-09-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CkxRa0UxUT3o1dMtHnRnOBYbi-pgBhrxJzLrBPDQ13QMHqb3nfi_mGtnuwjWQ-e7wN4e3wnuWav_msZZOFgXY8AcIziro28UkDDpUw267LKnd_hN4rjvEuunFgkYFaFhiMFUKS51oCMXIa1YeZtD5A
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E5%B9%BF%E8%81%94%E8%BE%BE-Linkworks-msgbroadcastuploadfile.aspx-%E5%90%8E%E5%8F%B0%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://github.com/adminlove520/pocWiki/blob/main/%E5%B9%BF%E8%81%94%E8%BE%BEoa%20%E5%90%8E%E5%8F%B0%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://developer.aliyun.com/article/1333017
- https://blog.csdn.net/qq_44905116/article/details/137102773
- https://github.com/luck-ying/Library-POC/blob/master/%E5%B9%BF%E8%BE%BE%E8%81%94/%E5%B9%BF%E8%81%94%E8%BE%BELinkworks_msgbroadcastuploadfile.aspx%E5%90%8E%E5%8F%B0%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.py
- https://bbs.decoyit.com/thread-595-1-1.html
- https://github.com/OracleNep/GlodonScan
---

# glodon-oa-msgbroadcastuploadfile-uploadfile: 广联达oa 后台文件上传漏洞 (需登录)

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CkxRa0UxUT3o1dMtHnRnOBYbi-pgBhrxJzLrBPDQ13QMHqb3nfi_mGtnuwjWQ-e7wN4e3wnuWav_msZZOFgXY8AcIziro28UkDDpUw267LKnd_hN4rjvEuunFgkYFaFhiMFUKS51oCMXIa1YeZtD5A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：广联达oa
- **收录日期**：2025-09-01
- **PoC 状态**：Not yet public

## 描述

广联达oa 存在任意文件上传漏洞。需要先利用 广联达 OA SQL注入漏洞获取 admin 密码，然后登录后通过 /gtp/im/services/group/msgbroadcastuploadfile.aspx 文件上传接口上传任意文件。FOFA: body="/Services/Identification/"

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E5%B9%BF%E8%81%94%E8%BE%BE-Linkworks-msgbroadcastuploadfile.aspx-%E5%90%8E%E5%8F%B0%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://github.com/adminlove520/pocWiki/blob/main/%E5%B9%BF%E8%81%94%E8%BE%BEoa%20%E5%90%8E%E5%8F%B0%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://developer.aliyun.com/article/1333017
- https://blog.csdn.net/qq_44905116/article/details/137102773
- https://github.com/luck-ying/Library-POC/blob/master/%E5%B9%BF%E8%BE%BE%E8%81%94/%E5%B9%BF%E8%81%94%E8%BE%BELinkworks_msgbroadcastuploadfile.aspx%E5%90%8E%E5%8F%B0%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.py
- https://bbs.decoyit.com/thread-595-1-1.html
- https://github.com/OracleNep/GlodonScan
