---
title: 通达OA /vmeet/wbUpload.php 路径存在任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 通达
product: 通达OA
published: '2023-03-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jxKUeHLN4UdbvFY1wgQD6xO0dNcJ18JaqMwXnQzyc-eqaacS9vcacCpMDXcCJ3KjMsPRjj7H2e9mvD6ArJ68eqtoo-RSJmAL5UtvJ9YMHw0vllF0wMmU-j8ml4Q
references:
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/%E9%80%9A%E8%BE%BEoa/%E9%80%9A%E8%BE%BEoa%20%E4%BB%BB%E6%84%8F%E2%BD%82%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E/
- https://www.cnblogs.com/null1433/p/12767915.html
- http://wooyun.2xss.cc/bug_detail.php?wybug_id=wooyun-2013-037642
- https://www.ddpoc.com/DVB-2021-1558.html
- https://blog.csdn.net/weixin_33330762/article/details/115644898
- https://disk.scan.cm/All_wiki/yougar0.github.io%28%E5%9F%BA%E4%BA%8E%E9%9B%B6%E7%BB%84%E5%85%AC%E5%BC%80%E6%BC%8F%E6%B4%9E%E5%BA%93%20%2B%20PeiQi%E6%96%87%E5%BA%93%E7%9A%84%E4%B8%80%E4%BA%9B%E6%BC%8F%E6%B4%9E%29-20210715/Web%E5%AE%89%E5%85%A8/%E9%80%9A%E8%BE%BEoa/%E9%80%9A%E8%BE%BEoa%20%E4%BB%BB%E6%84%8F%E2%BD%82%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.getmonero.us/down/www.0-sec.org/0day/%E9%80%9A%E8%BE%BEoa/11.html
---

# 通达OA /vmeet/wbUpload.php 路径存在任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jxKUeHLN4UdbvFY1wgQD6xO0dNcJ18JaqMwXnQzyc-eqaacS9vcacCpMDXcCJ3KjMsPRjj7H2e9mvD6ArJ68eqtoo-RSJmAL5UtvJ9YMHw0vllF0wMmU-j8ml4Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：通达OA
- **收录日期**：2023-03-22
- **PoC 状态**：Not yet public

## 描述

通达OA系统/general/vmeet/wbUpload.php文件fileName参数无需登陆getshell

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/%E9%80%9A%E8%BE%BEoa/%E9%80%9A%E8%BE%BEoa%20%E4%BB%BB%E6%84%8F%E2%BD%82%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E/
- https://www.cnblogs.com/null1433/p/12767915.html
- http://wooyun.2xss.cc/bug_detail.php?wybug_id=wooyun-2013-037642
- https://www.ddpoc.com/DVB-2021-1558.html
- https://blog.csdn.net/weixin_33330762/article/details/115644898
- https://disk.scan.cm/All_wiki/yougar0.github.io%28%E5%9F%BA%E4%BA%8E%E9%9B%B6%E7%BB%84%E5%85%AC%E5%BC%80%E6%BC%8F%E6%B4%9E%E5%BA%93%20%2B%20PeiQi%E6%96%87%E5%BA%93%E7%9A%84%E4%B8%80%E4%BA%9B%E6%BC%8F%E6%B4%9E%29-20210715/Web%E5%AE%89%E5%85%A8/%E9%80%9A%E8%BE%BEoa/%E9%80%9A%E8%BE%BEoa%20%E4%BB%BB%E6%84%8F%E2%BD%82%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.getmonero.us/down/www.0-sec.org/0day/%E9%80%9A%E8%BE%BEoa/11.html
