---
title: 狮子鱼CMS image_upload.php 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 狮子鱼CMS
published: '2022-04-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XtAmGB9ra4kz8--sqhN3hX-HZEfyPDG5ibX9_JlXngUdkcL6lUAKxc6YbQpbNHh_Gw16vNwwi4Tj_NOnvzGRpMmviVI9nloLtfb3--6Y-ZBk
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/cms/%E7%8B%AE%E5%AD%90%E9%B1%BCCMS-image_upload.php-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0.md
- https://blog.csdn.net/qq_35938621/article/details/123825394
- https://www.ddpoc.com/DVB-2021-2691.html
- https://www.saury.net/comprehensive/docs/cms-poc
- https://www.cnblogs.com/Domren/articles/19079760
- https://github.com/wgpsec/peiqi-wiki/blob/master/PeiQi_Wiki/CMS%E6%BC%8F%E6%B4%9E/%E7%8B%AE%E5%AD%90%E9%B1%BCCMS/README.md
- https://disk.scan.cm/All_wiki/%E4%BD%A9%E5%A5%87PeiQi-WIKI-POC-2021-7-20%E6%BC%8F%E6%B4%9E%E5%BA%93/_book/PeiQi_Wiki/CMS%E6%BC%8F%E6%B4%9E/%E7%8B%AE%E5%AD%90%E9%B1%BCCMS/%E7%8B%AE%E5%AD%90%E9%B1%BCCMS%20image_upload.php%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0.html
- https://www.saury.net/1024.html
---

# 狮子鱼CMS image_upload.php 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XtAmGB9ra4kz8--sqhN3hX-HZEfyPDG5ibX9_JlXngUdkcL6lUAKxc6YbQpbNHh_Gw16vNwwi4Tj_NOnvzGRpMmviVI9nloLtfb3--6Y-ZBk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：狮子鱼CMS
- **收录日期**：2022-04-26
- **PoC 状态**：Not yet public

## 描述

狮子鱼社区团购系统的/Common/ckeditor/plugins/multiimg/dialogs/image_upload.php存在任意文件上传漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/cms/%E7%8B%AE%E5%AD%90%E9%B1%BCCMS-image_upload.php-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0.md
- https://blog.csdn.net/qq_35938621/article/details/123825394
- https://www.ddpoc.com/DVB-2021-2691.html
- https://www.saury.net/comprehensive/docs/cms-poc
- https://www.cnblogs.com/Domren/articles/19079760
- https://github.com/wgpsec/peiqi-wiki/blob/master/PeiQi_Wiki/CMS%E6%BC%8F%E6%B4%9E/%E7%8B%AE%E5%AD%90%E9%B1%BCCMS/README.md
- https://disk.scan.cm/All_wiki/%E4%BD%A9%E5%A5%87PeiQi-WIKI-POC-2021-7-20%E6%BC%8F%E6%B4%9E%E5%BA%93/_book/PeiQi_Wiki/CMS%E6%BC%8F%E6%B4%9E/%E7%8B%AE%E5%AD%90%E9%B1%BCCMS/%E7%8B%AE%E5%AD%90%E9%B1%BCCMS%20image_upload.php%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0.html
- https://www.saury.net/1024.html
