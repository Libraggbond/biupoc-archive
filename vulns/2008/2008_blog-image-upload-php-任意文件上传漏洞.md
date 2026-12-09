---
title: BLOG 'image_upload.php' 任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: php
product: PHP
published: '2008-12-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Ur6DE3SCPIit6QXU1czs9F9t4aSOMhXISsEy-g5mmsoJla_4LisZzQ-HBHsKvRveDpfH3lgLBkC88VY0Sl47WVoU2eoQSQ7u5YqP
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/cms/%E7%8B%AE%E5%AD%90%E9%B1%BCCMS-image_upload.php-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0.md
- https://blog.csdn.net/qq_36334672/article/details/137110982
- https://cn-sec.com/archives/2945139.html
- https://www.exploit-db.com/exploits/7537
- https://cxsecurity.com/cveshow/CVE-2008-5732/
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%8F%8B%E7%82%B9%E5%BB%BA%E7%AB%99%E7%B3%BB%E7%BB%9F/%E5%8F%8B%E7%82%B9%E5%BB%BA%E7%AB%99%E7%B3%BB%E7%BB%9Fimage_upload.php%E5%AD%98%E5%9C%A8%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_35938621/article/details/123825394
- https://www.ddpoc.com/DVB-2021-2691.html
---

# BLOG 'image_upload.php' 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Ur6DE3SCPIit6QXU1czs9F9t4aSOMhXISsEy-g5mmsoJla_4LisZzQ-HBHsKvRveDpfH3lgLBkC88VY0Sl47WVoU2eoQSQ7u5YqP) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：PHP
- **收录日期**：2008-12-27
- **PoC 状态**：Not yet public

## 描述

KafooeyBlog 1.55b版本的lib/image_upload.php中存在无限制文件上传漏洞。远程攻击者通过上传一个具有可执行扩展名的文件并通过对该文件提交一个直接请求来读取，以执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/cms/%E7%8B%AE%E5%AD%90%E9%B1%BCCMS-image_upload.php-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0.md
- https://blog.csdn.net/qq_36334672/article/details/137110982
- https://cn-sec.com/archives/2945139.html
- https://www.exploit-db.com/exploits/7537
- https://cxsecurity.com/cveshow/CVE-2008-5732/
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%8F%8B%E7%82%B9%E5%BB%BA%E7%AB%99%E7%B3%BB%E7%BB%9F/%E5%8F%8B%E7%82%B9%E5%BB%BA%E7%AB%99%E7%B3%BB%E7%BB%9Fimage_upload.php%E5%AD%98%E5%9C%A8%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_35938621/article/details/123825394
- https://www.ddpoc.com/DVB-2021-2691.html
