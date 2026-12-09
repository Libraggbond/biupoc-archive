---
title: 用友NC DownloadServlet 接口存在反序列化漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: 用友
product: 用友NC
published: '2023-02-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ZzppzluJ4ngRTsjRGLbFh53J36xiHZLAnes0LFg2z0n5UfOXdRvLh5rqJHmh0lvNOiChJVt040depdGa_4cVdC0Tb36y3Eh-vApIvhZxSQo7Cw
references:
- https://github.com/bmth666/Yongyou-Unserialize-plus
- https://www.cnblogs.com/pursue-security/p/17794849.html
- https://cn-sec.com/archives/2108907.html
- https://github.com/eeeeeeeeee-code/POC
- https://zgao.top/%E7%94%A8%E5%8F%8B%E5%A4%9A%E4%B8%AA%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0%E5%90%88%E9%9B%86/
- https://blog.csdn.net/qq_39573664/article/details/135362806
- https://hackeyes.github.io/2021/04/16/%E7%94%A8%E5%8F%8BNC%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E/
- https://disk.scan.cm/All_wiki/%E4%BD%A9%E5%A5%87PeiQi-WIKI-POC-2021-7-20%E6%BC%8F%E6%B4%9E%E5%BA%93/PeiQi_Wiki/OA%E4%BA%A7%E5%93%81%E6%BC%8F%E6%B4%9E/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20NC%20%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96RCE%E6%BC%8F%E6%B4%9E.md
- https://www.ufida168.com/case_detail/3199.html
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/%E7%94%A8%E5%8F%8Bnc/%E7%94%A8%E5%8F%8Bnc%206.5%20%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E/
---

# 用友NC DownloadServlet 接口存在反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZzppzluJ4ngRTsjRGLbFh53J36xiHZLAnes0LFg2z0n5UfOXdRvLh5rqJHmh0lvNOiChJVt040depdGa_4cVdC0Tb36y3Eh-vApIvhZxSQo7Cw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：用友NC
- **收录日期**：2023-02-02
- **PoC 状态**：Not yet public

## 描述

用友NC nc.document.pub.fileSystem.servlet.DownloadServlet反序列化

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/bmth666/Yongyou-Unserialize-plus
- https://www.cnblogs.com/pursue-security/p/17794849.html
- https://cn-sec.com/archives/2108907.html
- https://github.com/eeeeeeeeee-code/POC
- https://zgao.top/%E7%94%A8%E5%8F%8B%E5%A4%9A%E4%B8%AA%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0%E5%90%88%E9%9B%86/
- https://blog.csdn.net/qq_39573664/article/details/135362806
- https://hackeyes.github.io/2021/04/16/%E7%94%A8%E5%8F%8BNC%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E/
- https://disk.scan.cm/All_wiki/%E4%BD%A9%E5%A5%87PeiQi-WIKI-POC-2021-7-20%E6%BC%8F%E6%B4%9E%E5%BA%93/PeiQi_Wiki/OA%E4%BA%A7%E5%93%81%E6%BC%8F%E6%B4%9E/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20NC%20%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96RCE%E6%BC%8F%E6%B4%9E.md
- https://www.ufida168.com/case_detail/3199.html
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/%E7%94%A8%E5%8F%8Bnc/%E7%94%A8%E5%8F%8Bnc%206.5%20%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E/
