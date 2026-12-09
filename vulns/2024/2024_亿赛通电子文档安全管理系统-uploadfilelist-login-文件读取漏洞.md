---
title: 亿赛通电子文档安全管理系统 /UploadFileList;login 文件读取漏洞
cve: ''
severity: 中危
type: 文件读取,两高一弱
vendor: ''
product: 亿赛通电子文档安全管理系统
published: '2024-08-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/iUMTl2AmXJv6HRPLdOfpAeNRq36uQb7AajG-UEYZuBzmVUyGqO6-HNuKvArCq6K2hh-GeFbX9-p07XQ5Wg1VkJfvrK4iPYnYUL-K-iPwhpfem-qeG886yVv5n771j4jUcx4tmPBVUcCfysI
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FUploadFileList%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://y4tacker.github.io/2023/12/13/year/2023/12/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E6%B5%85%E6%9E%90/
- https://cn-sec.com/archives/2450693.html
- https://cn-sec.com/archives/2870015.html
- https://cn-sec.com/archives/2465320.html
- https://cn-sec.com/archives/2372549.html
- https://blog.csdn.net/zkaqlaoniao/article/details/135262103
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.sxcast.edu.cn/uploadfile/ueditor/file/202510/1761869308d5a4ea.pdf
- https://github.com/ax1sX/SecurityList/blob/main/Java_OA/CDGServer3_old.md
- https://zhuanlan.zhihu.com/p/4249525215
- https://caidaome.com/?post=717
---

# 亿赛通电子文档安全管理系统 /UploadFileList;login 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iUMTl2AmXJv6HRPLdOfpAeNRq36uQb7AajG-UEYZuBzmVUyGqO6-HNuKvArCq6K2hh-GeFbX9-p07XQ5Wg1VkJfvrK4iPYnYUL-K-iPwhpfem-qeG886yVv5n771j4jUcx4tmPBVUcCfysI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：文件读取,两高一弱
- **影响产品**：亿赛通电子文档安全管理系统
- **收录日期**：2024-08-09
- **PoC 状态**：Not yet public

## 描述

亿赛通电子文档安全管理系统（简称：CDG）是一款电子文档安全加密软件，该系统利用驱动层透明加密技术，通过对电子文档的加密保护，防止内部员工泄密和外部人员非法窃取企业核心重要数据资产，对电子文档进行全生命周期防护，实现电子文档的数据安全。&nbsp;亿赛通电子文档安全管理系统任意文件读取漏洞，攻击者可通过此漏洞获取敏感信息。&nbsp;

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FUploadFileList%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://y4tacker.github.io/2023/12/13/year/2023/12/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E6%B5%85%E6%9E%90/
- https://cn-sec.com/archives/2450693.html
- https://cn-sec.com/archives/2870015.html
- https://cn-sec.com/archives/2465320.html
- https://cn-sec.com/archives/2372549.html
- https://blog.csdn.net/zkaqlaoniao/article/details/135262103
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.sxcast.edu.cn/uploadfile/ueditor/file/202510/1761869308d5a4ea.pdf
- https://github.com/ax1sX/SecurityList/blob/main/Java_OA/CDGServer3_old.md
- https://zhuanlan.zhihu.com/p/4249525215
- https://caidaome.com/?post=717
