---
title: Docker Registry 未授权访问漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: docker
published: '2021-03-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ocZDJuGclQ_W7jj9cp_fvhKiHk3LPgjcAa0bL8uVn_fZghU62oMghhOwxldtRcHaemi9eRr6nJctNz8qwtuU-Z0
references:
- https://askding.github.io/Kali/Exploit/Docker.html
- https://github.com/Soufaker/docker_v2_catalog
- https://www.cnblogs.com/f-carey/p/18055849
- https://comate.baidu.com/zh/page/nzpsd0vyl7i
- https://avd.aliyun.com/detail?id=AVD-2021-883384
- https://cn-sec.com/archives/3453798.html
- https://www.sec-wiki.com/news/10177
- https://blog.csdn.net/Thunderclap_/article/details/125774463
- https://www.cnblogs.com/taoqinggang/articles/17863783.html
- https://github.com/vulhub/vulhub/blob/master/docker/unauthorized-rce/README.zh-cn.md
- https://www.acunetix.com/vulnerabilities/web/docker-registry-api-is-accessible-without-authentication/
- https://comate.baidu.com/zh/page/6l3ourbq5tm
---

# Docker Registry 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ocZDJuGclQ_W7jj9cp_fvhKiHk3LPgjcAa0bL8uVn_fZghU62oMghhOwxldtRcHaemi9eRr6nJctNz8qwtuU-Z0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：docker
- **收录日期**：2021-03-11
- **PoC 状态**：Not yet public

## 描述

Docker Registry 未授权访问指的是由于 Docker Registry 私有仓库搭建以后默认其他所有客户端均可以 push、pull 镜像， 如果不设置用户认证方法来对 Docker 仓库进行权限保护，对 Docker Registry 中的数据安全造成隐患。该漏洞会导致 Docker 服务器的数据被泄漏、篡改和删除，配置文件被修改，甚至通过提权来控制服务器，危害十分严重。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://askding.github.io/Kali/Exploit/Docker.html
- https://github.com/Soufaker/docker_v2_catalog
- https://www.cnblogs.com/f-carey/p/18055849
- https://comate.baidu.com/zh/page/nzpsd0vyl7i
- https://avd.aliyun.com/detail?id=AVD-2021-883384
- https://cn-sec.com/archives/3453798.html
- https://www.sec-wiki.com/news/10177
- https://blog.csdn.net/Thunderclap_/article/details/125774463
- https://www.cnblogs.com/taoqinggang/articles/17863783.html
- https://github.com/vulhub/vulhub/blob/master/docker/unauthorized-rce/README.zh-cn.md
- https://www.acunetix.com/vulnerabilities/web/docker-registry-api-is-accessible-without-authentication/
- https://comate.baidu.com/zh/page/6l3ourbq5tm
