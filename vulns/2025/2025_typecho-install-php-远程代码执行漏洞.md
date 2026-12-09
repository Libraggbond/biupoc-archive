---
title: Typecho /install.php 远程代码执行漏洞
cve: ''
severity: 严重
type: 代码执行,两高一弱
vendor: typecho
product: Typecho
published: '2025-02-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VwZpu70Hp3MeAxB7cTU20EXQzkQ8Hvz5ae4jsnyw-07EmBqd8YXC4UvFLpicREMqm3rpeQgnE2pnTGTtJ8GWWtDdB36RE7V3
references:
- https://www.wangsansan.com/archives/18/
- https://github.com/typecho/typecho/issues/619
- https://www.cnblogs.com/wuhongbin/p/15526142.html
- https://cn.t00ls.com/articles-42355.html
- https://blog.nsfocus.net/typecho-vulnerability-analysis/
- https://zhuanlan.zhihu.com/p/611495872
- https://rivers.chaitin.cn/blog/cq94bip0lnechd242un0
- https://blog.csdn.net/weixin_43058307/article/details/119118504
- https://kylingit.com/blog/typecho-install.php-%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://cloud.tencent.com/developer/article/1922080
- https://yoga7xm.top/2019/06/01/typecho/
- https://www.cnblogs.com/zhaijiahui/p/7763804.html
- https://zhuanlan.zhihu.com/p/627527259
- https://lorexxar.cn/2017/10/26/typecho-getshell/
- https://github.com/advisories/GHSA-fw8v-fr5c-x5f2
- https://www.tenable.com/cve/CVE-2023-24114
- https://medium.com/@knownsec404team/analysis-of-typecho-front-end-getshell-vulnerability-4c1ce43eaeaa
- https://github.com/typecho/typecho/issues/1523
---

# Typecho /install.php 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VwZpu70Hp3MeAxB7cTU20EXQzkQ8Hvz5ae4jsnyw-07EmBqd8YXC4UvFLpicREMqm3rpeQgnE2pnTGTtJ8GWWtDdB36RE7V3) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码执行,两高一弱
- **影响产品**：Typecho
- **收录日期**：2025-02-14
- **PoC 状态**：Not yet public

## 描述

Typecho 是一个基于 PHP 的博客系统，广泛用于个人和企业博客管理。Typecho v1.1 版本的 /install.php 文件存在远程代码执行漏洞。由于安装完成后未自动删除 install.php 文件，攻击者可通过特制的请求利用反序列化漏洞，执行任意代码，获取服务器权限并控制整个服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.wangsansan.com/archives/18/
- https://github.com/typecho/typecho/issues/619
- https://www.cnblogs.com/wuhongbin/p/15526142.html
- https://cn.t00ls.com/articles-42355.html
- https://blog.nsfocus.net/typecho-vulnerability-analysis/
- https://zhuanlan.zhihu.com/p/611495872
- https://rivers.chaitin.cn/blog/cq94bip0lnechd242un0
- https://blog.csdn.net/weixin_43058307/article/details/119118504
- https://kylingit.com/blog/typecho-install.php-%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://cloud.tencent.com/developer/article/1922080
- https://yoga7xm.top/2019/06/01/typecho/
- https://www.cnblogs.com/zhaijiahui/p/7763804.html
- https://zhuanlan.zhihu.com/p/627527259
- https://lorexxar.cn/2017/10/26/typecho-getshell/
- https://github.com/advisories/GHSA-fw8v-fr5c-x5f2
- https://www.tenable.com/cve/CVE-2023-24114
- https://medium.com/@knownsec404team/analysis-of-typecho-front-end-getshell-vulnerability-4c1ce43eaeaa
- https://github.com/typecho/typecho/issues/1523
