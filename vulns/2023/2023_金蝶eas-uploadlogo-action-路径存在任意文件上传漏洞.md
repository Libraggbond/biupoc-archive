---
title: 金蝶EAS /uploadLogo.action 路径存在任意文件上传漏洞
cve: ''
severity: 高危
type: 文件上传
vendor: 金蝶
product: 金蝶EAS
published: '2023-09-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/dHZjk4L2jlUoP8EekmcWP1Em-viWyvj4rB_DqcUGc5-PawllkdEbfyRK0k8nnCFxj58MjcIHxyMzD0FDFGFsXm4_J3Dfn_nJFo4lTrarUW2qpSlGjN8QcbBKiNk
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E9%87%91%E8%9D%B6OA-EAS%E7%B3%BB%E7%BB%9F-uploadLogo.action-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/spmonkey/p/17843406.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%87%91%E8%9D%B6/%E9%87%91%E8%9D%B6OA-EAS%E7%B3%BB%E7%BB%9F%20uploadLogo.action%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_40550150/article/details/137101264
- https://blog.csdn.net/hackzkaq/article/details/133812942
- https://cn-sec.com/archives/2110692.html
- https://blog.csdn.net/weixin_29327977/article/details/158988571
- https://www.secevery.com/toBugInfo?id=1859082975188926466
- https://peiqi.wgpsec.org/dynamic/
---

# 金蝶EAS /uploadLogo.action 路径存在任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dHZjk4L2jlUoP8EekmcWP1Em-viWyvj4rB_DqcUGc5-PawllkdEbfyRK0k8nnCFxj58MjcIHxyMzD0FDFGFsXm4_J3Dfn_nJFo4lTrarUW2qpSlGjN8QcbBKiNk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件上传
- **影响产品**：金蝶EAS
- **收录日期**：2023-09-13
- **PoC 状态**：Not yet public

## 描述

由于金蝶EAS存在前台文件上传漏洞，未经过身份验证的恶意攻击者通过发送特殊的HTTP请求来上传文件，成功利用此漏洞可获取目标服务器的控制权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E9%87%91%E8%9D%B6OA-EAS%E7%B3%BB%E7%BB%9F-uploadLogo.action-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/spmonkey/p/17843406.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%87%91%E8%9D%B6/%E9%87%91%E8%9D%B6OA-EAS%E7%B3%BB%E7%BB%9F%20uploadLogo.action%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_40550150/article/details/137101264
- https://blog.csdn.net/hackzkaq/article/details/133812942
- https://cn-sec.com/archives/2110692.html
- https://blog.csdn.net/weixin_29327977/article/details/158988571
- https://www.secevery.com/toBugInfo?id=1859082975188926466
- https://peiqi.wgpsec.org/dynamic/
