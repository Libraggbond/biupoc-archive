---
title: KindEditor /upload_json.php 路径存在任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: kindsoft
product: KindEditor
published: '2023-03-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RFJb75-PpX83r2F-Uubj3TY-zEGujQ22io4ENpRIZpDr8xgzFV3ISZHEhyPg6x2A5im5ugLb-eodz1qkxWJpmbSAimIo_fnjyuy4-bS41FMlJNnDFX5dxURxYw
references:
- https://www.cnblogs.com/iAmSoScArEd/p/10575936.html
- https://blog.csdn.net/m0_65150886/article/details/135368686
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Kindeditor/%EF%BC%88CVE-2017-1002024%EF%BC%89Kindeditor%20%3C%3D4.1.11%20%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E/
- https://github.com/kindsoft/kindeditor/issues/249
- https://cloud.tencent.com/developer/article/2096447
- https://www.anquanke.com/post/id/171422
- https://zhuanlan.zhihu.com/p/57598526
- https://baizesec.github.io/bylibrary/%E6%BC%8F%E6%B4%9E%E5%BA%93/02-%E7%BC%96%E8%BE%91%E5%99%A8%E6%BC%8F%E6%B4%9E/Kindeditor/kindeditor%204.1.11%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E/
- https://www.exploit-db.com/exploits/38385
- https://www.anquanke.com/post/id/210985
- https://cn-sec.com/archives/1730145.html
- https://developer.aliyun.com/article/824575
---

# KindEditor /upload_json.php 路径存在任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RFJb75-PpX83r2F-Uubj3TY-zEGujQ22io4ENpRIZpDr8xgzFV3ISZHEhyPg6x2A5im5ugLb-eodz1qkxWJpmbSAimIo_fnjyuy4-bS41FMlJNnDFX5dxURxYw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：KindEditor
- **收录日期**：2023-03-14
- **PoC 状态**：Not yet public

## 描述

kindeditor编辑器<=4.1.10版本upload_json.php文件存在文件上传漏洞，可以上传恶意文件到服务器，获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/iAmSoScArEd/p/10575936.html
- https://blog.csdn.net/m0_65150886/article/details/135368686
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Kindeditor/%EF%BC%88CVE-2017-1002024%EF%BC%89Kindeditor%20%3C%3D4.1.11%20%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E/
- https://github.com/kindsoft/kindeditor/issues/249
- https://cloud.tencent.com/developer/article/2096447
- https://www.anquanke.com/post/id/171422
- https://zhuanlan.zhihu.com/p/57598526
- https://baizesec.github.io/bylibrary/%E6%BC%8F%E6%B4%9E%E5%BA%93/02-%E7%BC%96%E8%BE%91%E5%99%A8%E6%BC%8F%E6%B4%9E/Kindeditor/kindeditor%204.1.11%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E/
- https://www.exploit-db.com/exploits/38385
- https://www.anquanke.com/post/id/210985
- https://cn-sec.com/archives/1730145.html
- https://developer.aliyun.com/article/824575
