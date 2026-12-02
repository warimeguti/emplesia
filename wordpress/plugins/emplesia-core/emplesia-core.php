<?php
/**
 * Plugin Name: Emplesia Core
 * Description: Site functions for Emplesia that should not depend on the theme: Component and Location for stories and blog posts; tidy summaries and source links for posts copied from the old Blogger blog.
 * Version: 0.2.0
 * Requires at least: 6.5
 * Requires PHP: 7.4
 * Author: Emplesia Inc.
 * License: GPL-2.0-or-later
 * Text Domain: emplesia-core
 *
 * @package emplesia-core
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

/**
 * Component (Rosa's three areas of work) and Location (Port Moresby, Madang).
 */
function emplesia_core_taxonomies() {
	register_taxonomy(
		'component',
		array( 'post' ),
		array(
			'labels'            => array(
				'name'          => __( 'Components', 'emplesia-core' ),
				'singular_name' => __( 'Component', 'emplesia-core' ),
				'add_new_item'  => __( 'Add new component', 'emplesia-core' ),
				'menu_name'     => __( 'Components', 'emplesia-core' ),
			),
			'description'       => __( 'Which area of Emplesia’s work a post belongs to.', 'emplesia-core' ),
			'public'            => true,
			'hierarchical'      => true,
			'show_in_rest'      => true,
			'show_admin_column' => true,
			'rewrite'           => array( 'slug' => 'component', 'hierarchical' => true ),
		)
	);
	register_taxonomy(
		'location',
		array( 'post' ),
		array(
			'labels'            => array(
				'name'          => __( 'Locations', 'emplesia-core' ),
				'singular_name' => __( 'Location', 'emplesia-core' ),
				'add_new_item'  => __( 'Add new location', 'emplesia-core' ),
				'menu_name'     => __( 'Locations', 'emplesia-core' ),
			),
			'description'       => __( 'Where the activity took place.', 'emplesia-core' ),
			'public'            => true,
			'hierarchical'      => true,
			'show_in_rest'      => true,
			'show_admin_column' => true,
			'rewrite'           => array( 'slug' => 'location' ),
		)
	);
}
add_action( 'init', 'emplesia_core_taxonomies' );

/**
 * Flush links once when the plugin is switched on, so /component/... pages work.
 */
function emplesia_core_activate() {
	emplesia_core_taxonomies();
	flush_rewrite_rules();
}
register_activation_hook( __FILE__, 'emplesia_core_activate' );

/**
 * Posts copied from the old Blogger blog end with a link back to the original.
 *
 * @param string $content Post content.
 * @return string
 */
function emplesia_core_source_note( $content ) {
	if ( ! is_singular( 'post' ) || get_the_ID() !== get_queried_object_id() ) {
		return $content;
	}
	$url = get_post_meta( get_the_ID(), '_blogger_url', true );
	if ( ! $url ) {
		return $content;
	}
	return $content . '<p class="source-note">' . sprintf(
		/* translators: %s: link to the original blog post */
		esc_html__( 'First published on the %s.', 'emplesia-core' ),
		'<a href="' . esc_url( $url ) . '">' . esc_html__( 'Emplesia blog', 'emplesia-core' ) . '</a>'
	) . '</p>';
}
add_filter( 'the_content', 'emplesia_core_source_note', 20 );

/**
 * Card summaries for posts copied from Blogger: skip photo captions and the
 * "By NAME" line, so the summary starts with the story itself.
 *
 * @param string  $text Excerpt.
 * @param WP_Post $post Post.
 * @return string
 */
function emplesia_core_blogger_excerpt( $text, $post = null ) {
	$post = get_post( $post );
	if ( ! $post || has_excerpt( $post ) || ! get_post_meta( $post->ID, '_blogger_id', true ) ) {
		return $text;
	}
	$c = preg_replace( '~<table[^>]*tr-caption-container.*?</table>~is', '', $post->post_content );
	$c = html_entity_decode( wp_strip_all_tags( preg_replace( '~<[^>]+>~', ' ', strip_shortcodes( excerpt_remove_blocks( $c ) ) ) ), ENT_QUOTES, 'UTF-8' );
	$c = trim( preg_replace( '/\s+/u', ' ', str_replace( "\xC2\xA0", ' ', $c ) ) );
	$c = preg_replace( '/^[Bb][Yy]\s+\S+\s+\S+\s+(?=[A-Z])/u', '', $c );
	return wp_trim_words( $c, 28, '…' );
}
add_filter( 'get_the_excerpt', 'emplesia_core_blogger_excerpt', 10, 2 );
