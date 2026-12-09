---
title: 畅捷通T+ FileUploadHandler任意文件上传漏洞
cve: ''
severity: 严重
type: 任意文件上传
vendor: 用友
product: 畅捷通T+
published: '2024-08-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/in2oUvFbwpLHfjnNbOGzlDoPbmbB7NjzC-oK6ve9UZ0FFnEah2DvJJVuQF-Y_pECXB-bdIwTevg4b60vdSQrZYfhMl7FpqzyfMjXvzXcA9Y
references:
- https://blog.csdn.net/qq_48368964/article/details/142643837
- https://www.cnblogs.com/Domren/articles/18839928
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E7%94%A8%E5%8F%8B-%E7%95%85%E6%8D%B7%E9%80%9AT+-Upload.aspx-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://it.ruc.edu.cn/wlaq/b9e593cfb51742c9a55d1f7210815e9a.htm
- https://blog.nsfocus.net/t/
- https://www.secrss.com/articles/46391
- https://ddpoc.com/DVB-2024-7952.html
- https://github.com/plbplbp/loudong001/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E7%95%85%E6%8D%B7%E9%80%9ATPlus%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3FileUploadHandler.ashx%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/622179945
- https://www.o2oxy.cn/4104.html
- https://whoopscs.com/posts/cnvd-2022-60632/
- https://juejin.cn/post/7317878585943130164
---

# 畅捷通T+ FileUploadHandler任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/in2oUvFbwpLHfjnNbOGzlDoPbmbB7NjzC-oK6ve9UZ0FFnEah2DvJJVuQF-Y_pECXB-bdIwTevg4b60vdSQrZYfhMl7FpqzyfMjXvzXcA9Y) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：任意文件上传
- **影响产品**：畅捷通T+
- **收录日期**：2024-08-15
- **PoC 状态**：Not yet public

## 描述

畅捷通 T+是一款基于互联网的新型企业管理软件，功能模块包括：财务管理、采购管理、库存管理等。主要针对中小型工贸和商贸企业的财务业务一体化应用，融入了社交化、移动化、物联网、电子商务、互联网信息订阅等元素。畅捷通T+FileUploadHandler存在任意文件上传漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/qq_48368964/article/details/142643837
- https://www.cnblogs.com/Domren/articles/18839928
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E7%94%A8%E5%8F%8B-%E7%95%85%E6%8D%B7%E9%80%9AT+-Upload.aspx-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://it.ruc.edu.cn/wlaq/b9e593cfb51742c9a55d1f7210815e9a.htm
- https://blog.nsfocus.net/t/
- https://www.secrss.com/articles/46391
- https://ddpoc.com/DVB-2024-7952.html
- https://github.com/plbplbp/loudong001/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E7%95%85%E6%8D%B7%E9%80%9ATPlus%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3FileUploadHandler.ashx%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/622179945
- https://www.o2oxy.cn/4104.html
- https://whoopscs.com/posts/cnvd-2022-60632/
- https://juejin.cn/post/7317878585943130164
